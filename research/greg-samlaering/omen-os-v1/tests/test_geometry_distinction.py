"""Isolates the question: can a physically available distinction resolve
an alias using the existing local plasticity rule? No production writes."""
import json,os,fcntl,tempfile
from pathlib import Path
from contact import Contact
import native_worker as w

def actual(root, cap):
    c=Contact(root)
    try:
        c.capacity=fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)
        used=c.capacity//2
        left=used
        while left:left-=os.write(c.w,b"\0"*min(4096,left))
        pre=c.measure()
        before=(int(pre["file_present"]),used,c.capacity,4096)
        outcome=c.operate("write")
        return w.key(pre,"write"),"desktop:omenGeometry"+",".join(map(str,before))+":write",1 if outcome["accepted"] else -1
    finally:c.close()

def score(field,key,y):
    p=field.read(key,w.uniform())
    q=p[9]/(p[9]+p[7])
    return int((q>=.5)==(y==1)),(q-int(y==1))**2,q
def run():
    ratio=w.Field();geometry=w.Field();known=(65536,4096)
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);i=0
        for _ in range(20):
            for cap in known:
                a,b,y=actual(root/str(i),cap);i+=1
                assert ratio.contact(a,y,w.uniform())
                assert geometry.contact(b,y,w.uniform())
        result={"ratio":[],"geometry":[]}
        for _ in range(20):
            for cap in known:
                a,b,y=actual(root/str(i),cap);i+=1
                result["ratio"].append(score(ratio,a,y))
                result["geometry"].append(score(geometry,b,y))
        unseen=[]
        for cap in (8192,16384):
            a,b,y=actual(root/str(i),cap);i+=1
            unseen.append({"capacity":cap,"geometry_seen":b in geometry.rows,"actual":y,"geometry_q":score(geometry,b,y)[2]})
        return {"training_contacts":40,"holdout_contacts":40,
                "ratio_rows":len(ratio.rows),"geometry_rows":len(geometry.rows),
                "ratio_correct":sum(x[0] for x in result["ratio"]),
                "geometry_correct":sum(x[0] for x in result["geometry"]),
                "ratio_brier":sum(x[1] for x in result["ratio"])/40,
                "geometry_brier":sum(x[1] for x in result["geometry"])/40,
                "unseen":unseen}
if __name__=="__main__":print(json.dumps(run(),sort_keys=True))
