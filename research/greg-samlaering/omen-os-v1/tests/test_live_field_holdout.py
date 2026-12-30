"""Prospective frozen live native-field transfer to a separate kernel resource.
Read one current operative checkpoint, never modify it or the live Core.
"""
import json,os,fcntl,tempfile,math,hashlib
from pathlib import Path
from contact import Contact
import native_worker as w
def score(field,p,a,out):
    k=w.key(p,a);dist=field.read(k,w.uniform())
    y=int(out["accepted"]);q=dist[9]/(dist[9]+dist[7])
    exp=w.SP.ventet(dist)
    return k,q,y,exp,dist[9 if y else 7],sum((x-(i==(9 if y else 7)))**2 for i,x in enumerate(dist))
def run():
    raw=w.FIELD.read_bytes();v=json.loads(raw)
    field=w.native_rows(v["native_meta"])
    results=[];alias=[]
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);i=0
        for present in (0,1):
            for chunks in range(17):
                for a in w.ACTIONS:
                    c=Contact(root/str(i));i+=1
                    try:
                        assert c.capacity==65536
                        if present:assert c.operate("create")["accepted"]
                        for _ in range(chunks):assert c.operate("write")["accepted"]
                        pre=c.measure();r=c.operate(a);results.append(score(field,pre,a,r))
                    finally:c.close()
        for cap in (65536,4096):
            c=Contact(root/("alias-"+str(cap)))
            try:
                if c.capacity!=cap:c.capacity=fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)
                left=cap//2
                while left:left-=os.write(c.w,b"\0"*min(4096,left))
                pre=c.measure();r=c.operate("write")
                k,q,y,e,p,b=score(field,pre,"write",r)
                alias.append({"capacity":cap,"key":k,"prediction_conditional":q,"actual":r["errno"] or "accepted"})
            finally:c.close()
    assert alias[0]["key"]==alias[1]["key"] and alias[0]["actual"]!=alias[1]["actual"]
    n=len(results)
    confident=[r for r in results if r[3] is not None]
    return {"snapshot_sha":hashlib.sha256(raw).hexdigest(),"seq":v["seq"],"native_rows":len(field.rows),
        "test_contacts":n,"represented_contexts":sum(r[0] in field.rows for r in results),
        "correct_conditional":sum((r[1]>=.5)==bool(r[2]) for r in results),
        "conditional_brier":sum((r[1]-r[2])**2 for r in results)/n,
        "constant_brier":.25,"confident":len(confident),
        "confident_correct":sum(r[3]==(1 if r[2] else -1) for r in confident),
        "mean_actual_class_mass":sum(r[4] for r in results)/n,
        "uniform_actual_class_mass":1/17,"brier_17class":sum(r[5] for r in results)/n,
        "alias":alias}
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))

