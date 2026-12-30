"""Physical geometry and renewal of existing worker 709 on an isolated copy."""
import copy,fcntl,hashlib,importlib.util,json,os,sys,tempfile
from pathlib import Path
LAB=Path(__file__).resolve().parent
sys.path.append(str(LAB.parent.parent/"src"))
from contact import Contact
from native_protocol import Native,StaleContact,ContactPaused
import native_worker as w
def new_worker(path):
    whole=w.Whole(709,root=None);cell=w.inquiry.Cell(709);whole.restore_cell(cell)
    return w.restore(whole,cell,path)
def expected(v):return {k:v[k] for k in ("epoch","seq","before","geometry")}
def req(n):
    def f(m):
        if m["op"]=="native_view":return n.view({"worker":True})
        return n.act(m["action"],{"worker":True},m["expected"])
    return f
def q(p):return p[9]/(p[9]+p[7])
def score(p,y):return (q(p)-(y==1))**2
def make(root,cap,used):
    c=Contact(root)
    try:
        assert fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)==cap
        left=used
        while left:left-=os.write(c.w,b"\0"*min(left,4096))
        return c
    except BaseException:c.close();raise
def run():
    source=w.FIELD.read_bytes();before=json.loads(source)
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);state=root/"operative.json";state.write_bytes(source);b=new_worker(state)
        assert len(b.whole.meta.rows)==4096 and len(b.native.rows)==136
        old=copy.deepcopy(b.native.dump())
        truth=[];old_score=[];new_score=[];blank_score=[]
        def actual(i,cap,learn):
            c=make(root/str(i),cap,cap//2)
            try:
                n=Native(c,root/"pause");v=n.view({"worker":True})
                b.observe(v);key=w.geometry(v["before"],v["geometry"],"write");legacy=w.key(v["before"],"write")
                prior=b.geometry.read(key,w.uniform());teacher=b.native.read(legacy,w.uniform())
                r=n.act("write",{"worker":False})
                y=1 if r["effect"]["accepted"] else -1
                assert (y==1)==(cap==65536 or cap>=8192)
                w.receipt(r)
                if learn:
                    b.once(req(n),own=False);saved=copy.deepcopy(b.geometry.dump());count=b.count["other_local_witness"]
                    b.once(req(n),own=False);assert b.geometry.dump()==saved and b.count["other_local_witness"]==count
                else:
                    truth.append(y); old_score.append(score(teacher,y));new_score.append(score(prior,y));blank_score.append(score(w.uniform(),y))
                return key
            finally:c.close()
        for i in range(40):actual(i,65536 if i%2==0 else 4096,True)
        assert b.count["other_local_witness"]==40 and len(b.geometry.rows)==2
        for i in range(40,80):actual(i,65536 if i%2==0 else 4096,False)
        assert max(new_score)<0.02 and len(set(new_score))>=1
        seenkeys=set(b.geometry.rows)
        # New geometry is unknown BEFORE contact; no hard-coded capacity classifier.
        c=make(root/"unseen",8192,4096)
        try:
            n=Native(c,root/"pause");v=n.view({"worker":True});b.observe(v)
            k=w.geometry(v["before"],v["geometry"],"write")
            assert k not in seenkeys and b.geometry.read(k,w.uniform())==w.uniform()
            r=n.act("write",{"worker":False});assert r["effect"]["accepted"];b.once(req(n),own=False)
            assert k in b.geometry.rows
        finally:c.close()
        # Actual short drain (2048), rather than calling it a 4096-byte return.
        c=make(root/"partial",4096,2048)
        try:
            n=Native(c,root/"pause");v=n.view({"worker":True});b.observe(v)
            r=n.act("drain",{"worker":False});assert r["effect"]["accepted"] and r["effect"]["amount"]==2048
            w.receipt(r);b.once(req(n),own=False)
            bad=copy.deepcopy(r);bad["effect"]["amount"]=4096
            try:w.receipt(bad)
            except ValueError:pass
            else:raise AssertionError("false physical consequence accepted")
        finally:c.close()
        # Geometry changes while normalized ratio and sequence stay identical.
        c=make(root/"stale",65536,0)
        try:
            n=Native(c,root/"pause");v=n.view({"worker":True})
            assert fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,4096)==4096
            assert n.view({"worker":True})["before"]==v["before"]
            try:n.act("write",{"worker":True},expected(v))
            except StaleContact:pass
            else:raise AssertionError("stale geometry used")
            assert n.seq==0
            n.toggle(True)
            try:n.act("write",{"worker":True},expected(n.view({"worker":True})))
            except ContactPaused:pass
            else:raise AssertionError("pause ignored")
            n.toggle(False)
            for _ in range(64):assert b.once(req(n))
            assert b.count["own_contact"]==64 and b.count["own_accepted"]>0 and b.count["own_refused"]>0
            b.once(req(n),own=False)
            n2=Native(c,root/"pause");n2.act("create",{"worker":False})
            rows=copy.deepcopy(b.geometry.dump());b.observe(n2.view({"worker":True}));assert b.geometry.dump()==rows
        finally:c.close()
        assert b.native.dump()==old
        w.save(b,state);after=json.loads(state.read_text())
        assert all(before[k]==after[k] for k in ("meta","rask","native_meta"))
        b2=new_worker(state);assert b2.geometry.dump()==b.geometry.dump() and b2.seen==b.seen and b2.cell.seq==b.cell.seq
        spec=importlib.util.spec_from_file_location("legacy_candidate",LAB/"legacy-contact.py")
        legacy=importlib.util.module_from_spec(spec);spec.loader.exec_module(legacy)
        legacy.save_local(b2.whole,b2.cell,state);returned=json.loads(state.read_text())
        assert returned["native_geometry"]==after["native_geometry"] and returned["native_meta"]==after["native_meta"]
        # Full geometry field refuses new allocation instead of deleting existing relation.
        saturated=w.Bridge(b2.whole,b2.cell,rows=old)
        row=[w.uniform(),w.uniform(),0.]
        saturated.geometry=w.Field({f"desktop:omenG0,{i},65536,4096,4096:write":row for i in range(4096)})
        k="desktop:omenG0,8192,65536,4096,4096:write";frozen=copy.deepcopy(saturated.geometry.dump())
        saturated.learn(k,"desktop:omen0,2:write",1)
        assert saturated.count["geometry_no_slot"]==1 and saturated.geometry.dump()==frozen
        return {"copied_sha256":hashlib.sha256(source).hexdigest(),"old_meta_exact":len(before["meta"]),"old_native_exact":len(old),
                "train":40,"holdout":40,"old_brier":sum(old_score)/40,"geometry_brier":sum(new_score)/40,"blank_brier":sum(blank_score)/40,
                "own_contacts":b.count["own_contact"],"counts":dict(b.count),"geometry_rows":len(b.geometry.rows),"unknown_geometry":True,
                "stale_geometry_rejected":True,"partial_and_forgery":True,"roundtrip":True,"legacy_return":True,"saturation_preserves":True}
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))

