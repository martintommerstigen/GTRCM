"""Known regime transfer vs rapid alternation: physical geometry, not
a capacity->outcome rule, identifies a previous operative response.
Distinct kernels for each actual encounter and holdout.
Two kept peer roles, unknown geometries have no inherited prior."""
import os,fcntl,tempfile,json
from pathlib import Path
from test_worker_cycles import Contact,Field,uniform,learn,read,p_error
from test_worker_inheritance import fresh

def measured(root,cap):
    c=Contact(root)
    try:
        c.capacity=fcntl.fcntl(c.w,fcntl.F_SETPIPE_SZ,cap)
        used=c.capacity//2;left=used
        while left:left-=os.write(c.w,b'\0'*min(4096,left))
        # Physical quantity obtainable before the action, not a desired outcome.
        geom=(0,used,c.capacity,4096)
        y=1 if c.operate('write')['accepted'] else -1
        return geom,y
    finally:c.close()
def run():
    with tempfile.TemporaryDirectory() as td:
        root=Path(td);i=0
        def get(cap):
            nonlocal i
            i+=1;return measured(root/str(i),cap)
        peers={};global_peer=Field();total={'conditional':0.,'context_free':0.,'blank':0.};n=1024
        for j in range(n):
            cap=(65536,4096)[j%2]
            geom,y=get(cap);g2,truth=get(cap);assert geom==g2
            b=Field();learn(b,y)
            # Source selected by available relation not by actor age or truth.
            if geom in peers:f,_=fresh(peers[geom],y)
            else:f=b
            g,_=fresh(global_peer,y)
            for k,v in [('conditional',f),('context_free',g),('blank',b)]:total[k]+=p_error(read(v),truth)
            peers[geom]=f;global_peer=g
        unseen=[]
        for cap in (8192,16384):
            geom,y=get(cap);assert geom not in peers
            unseen.append({'capacity':cap,'inherited':False,'actual':y})
        return {'real_contacts':i,'depth':n,'retained_sources':len(peers),'mean_brier':{k:v/n for k,v in total.items()},'unseen':unseen}
if __name__=='__main__':print(json.dumps(run(),sort_keys=True))
