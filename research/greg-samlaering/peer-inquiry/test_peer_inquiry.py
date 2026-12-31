"""Real shared-material reciprocal inquiry plus mistaken-context/fragmentation controls."""
import sys,tempfile,fcntl,os,copy,json
from pathlib import Path
H=Path(__file__).parent; O=Path.home()/'claude/hel-greg/omen-os-v0/src'
sys.path.insert(0,str(O))
from contact import Contact
from native_protocol import Native
import native_worker as nw
from native_peers import Relation
from operative_plasticity import Field,uniform,prediction
from cell_inquiry import Cell,Offer
import greg_spor as SP
ACTIONS=nw.ACTIONS
CAP=8192
physical=0
def setup(root,p,n,fragment=False):
    c=Contact(root);assert fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,CAP)==CAP
    if p:assert c.operate('create')['accepted']
    if fragment:
        assert n==4096
        assert os.write(c.w,b'x'*4097)==4097 and len(os.read(c.r,1))==1
    elif n:assert os.write(c.w,b'x'*n)==n
    return c,Native(c,root/'pause')
def close(c):
    p=c.root;c.close();(p/'material').unlink(missing_ok=True);p.rmdir()
def offered(native):
    v=native.view({'worker':True})
    return v,{nw.geometry(v['before'],v['geometry'],a):a for a in ACTIONS}
def do(native,v,a):
    global physical
    r=native.act(a,{'worker':True},{k:v[k] for k in ('epoch','seq','before','geometry')})
    physical+=1
    _,key,legacy,y=nw.receipt(r);return key,y,r
def key(p,n,a):return f"desktop:omenG{p},{n},{CAP},4096,{4096 if a in ('write','drain') else 1}:{a}"
def fresh(root,p,n,a,fragment=False):
    c,s=setup(root,p,n,fragment)
    try:v,ops=offered(s);return do(s,v,a)[:2]
    finally:close(c)
def update(f,k,y):assert f.contact(k,y,uniform())
def choose(cell,s,own,peer,relation):
    v,ops=offered(s)
    for k in ops:
        if k not in cell.trace:
            q=SP.ventet(own.read(k,uniform()))
            if q is not None:cell.trace[k]=[q]
    order,previews=relation.order(ops,own.rows,peer.rows)
    t=cell.choose([Offer('same-native-material',k) for k in order])
    assert t and t.contact in ops
    return v,t,ops[t.contact],previews[t.contact]
def ownstep(cell,s,own,peer,rel):
    v,t,a,prior=choose(cell,s,own,peer,rel)
    k,y,r=do(s,v,a);assert k==t.contact and cell.receive(t,'observed',y)
    rel.encounter(k,prior,y);update(own,k,y)
    return a,y,r['geometry_before']['pipe_bytes'],r['geometry_after']['pipe_bytes']
with tempfile.TemporaryDirectory(prefix='peer-physical-') as td:
    root=Path(td)/'material'; A=Field();B=Field()
    # Distinct local dispositions: physically learn only write in A, drain in B.
    for p in (0,1):
        for n in (0,4096,8192):
            for _ in range(20):
                for f,a in ((A,'write'),(B,'drain')):
                    k,y=fresh(root,p,n,a);update(f,k,y)
    sourceA=copy.deepcopy(A.rows);sourceB=copy.deepcopy(B.rows)
    ar,br=Relation(),Relation()
    ay,by=Relation(),Relation()
    a_yoked=Field({key(p,n,'drain'):sourceB[key(p,{0:4096,4096:0,8192:8192}[n],'drain')] for p in (0,1) for n in (0,4096,8192)})
    b_yoked=Field({key(p,n,'write'):sourceA[key(p,{0:8192,4096:4096,8192:0}[n],'write')] for p in (0,1) for n in (0,4096,8192)})
    # Receiver comparisons from own actions. No prior credibility is granted.
    assert ar.preview(A.rows,B.rows,key(0,4096,'drain'))[2]==0.
    assert br.preview(B.rows,A.rows,key(0,0,'write'))[2]==0.
    for _ in range(12):
        for n in (4096,8192):
            k=key(1,n,'drain');real,wrong=ar.preview(A.rows,sourceB,k),ay.preview(A.rows,a_yoked.rows,k)
            kk,y=fresh(root,1,n,'drain');assert kk==k
            ar.encounter(k,real,y);ay.encounter(k,wrong,y);update(A,k,y)
        for n in (0,4096):
            k=key(1,n,'write');real,wrong=br.preview(B.rows,sourceA,k),by.preview(B.rows,b_yoked.rows,k)
            kk,y=fresh(root,1,n,'write');assert kk==k
            br.encounter(k,real,y);by.encounter(k,wrong,y);update(B,k,y)
    assert ar.state['drain'][0]>0 and br.state['write'][0]>0
    assert ay.state['drain'][0]<0 and by.state['write'][0]<0
    # Each source's original independently learned rows remain exact.
    assert all(A.rows[k]==r for k,r in sourceA.items()) and all(B.rows[k]==r for k,r in sourceB.items())
    a0,b0=copy.deepcopy(A.rows),copy.deepcopy(B.rows)
    # Test matched independent materials: same first situation, existing
    # Cell policy, yoked/source-free comparison; no winner label.
    def trial(ra,rb,ea,eb):
        AA,BB=Field(a0),Field(b0);ca,cb=Cell(1),Cell(2)
        c,s=setup(root,0,4096)
        try:
            # Both alter the SAME material. B's actual offered geometry is
            # different after A's act; no copied observation or outcome.
            x=ownstep(ca,s,AA,ea,ra)
            z=ownstep(cb,s,BB,eb,rb)
            return x,z
        finally:close(c)
    acopy,bcopy=Relation(copy.deepcopy(ar.dump())),Relation(copy.deepcopy(br.dump()))
    independent=trial(Relation(),Relation(),Field(sourceB),Field(sourceA))
    yoked=trial(Relation(ay.dump()),Relation(by.dump()),a_yoked,b_yoked)
    reciprocal=trial(acopy,bcopy,Field(sourceB),Field(sourceA))
    assert reciprocal==(('drain',1,4096,0),('write',1,0,4096)),reciprocal
    assert independent[0][0]!='drain' and yoked[0][0]!='drain',(independent,yoked)
    # Receiver's own open inquiry takes precedence over a peer's offer.
    c,s=setup(root,0,4096)
    try:
        cell=Cell(1);v,ops=offered(s);cell.open[key(0,4096,'remove')]=0
        assert choose(cell,s,Field(a0),Field(sourceB),Relation(ar.dump()))[2]=='remove'
    finally:close(c)
    # Contradiction: identical visible key, but physical fragmented pipe
    # returns NEI. Source has never received that hidden constraint.
    recv=Field(b0);r=Relation(br.dump());k=key(0,4096,'write')
    before=r.preview(recv.rows,sourceA,k)[2];assert before>0,before
    for _ in range(64):
        p=r.preview(recv.rows,sourceA,k);kk,y=fresh(root,0,4096,'write',True)
        assert kk==k and y==-1
        r.encounter(k,p,y);update(recv,k,y)
    after=r.preview(recv.rows,sourceA,k)[2];assert after==0 and r.state['write'][0]<0
    assert sourceA=={k:A.rows[k] for k in sourceA}
    state=copy.deepcopy(r.dump())
    assert not r.encounter(k,r.preview(recv.rows,sourceA,k),None) and r.dump()==state
    assert Relation(json.loads(json.dumps(state))).dump()==state
    # Same access, no source state mutation, missing source not an outcome.
    assert not r.encounter(k,r.preview(recv.rows,{},k),1) and r.dump()==state
    print(json.dumps(dict(physical_contacts=physical,reciprocal=reciprocal,no_source=independent,yoked=yoked,
        gain_positive={'a':ar.state['drain'][0],'b':br.state['write'][0]},
        gain_yoked={'a':ay.state['drain'][0],'b':by.state['write'][0]},
        authority_before=before,authority_after=after,gain_after=r.state['write'][0],
        receiver_open_question_precedes=True,unknown_unchanged=True,source_exact=True,roundtrip=True),sort_keys=True),flush=True)
