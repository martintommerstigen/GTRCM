#!/usr/bin/env python3
"""Additional-model test: equal-rate physically distinguishable free-port pairs.
NOT implied by cap=5, locality, symmetry, or GTRCM P0. This is a new REP.
Run: python3 port_cap5.py 10000 5000
Uses the incremental G from the already-published Truls cap=5 model.
"""
import os,sys,json,random,time
from concurrent.futures import ProcessPoolExecutor
sys.path.insert(0,os.path.abspath(os.path.join(os.path.dirname(__file__),'..','capacity_selection_2026_10_27')))
from capacity_sweep import G

class PortG(G):
    def choose(self,R,theta=None):
        groups=[];total=0
        for (d1,d2),edges in self.groups.items():
            if edges:
                channels=len(edges)*(5-d1)*(5-d2)
                groups.append((edges,channels))
                total+=channels
        selected=R.randrange(total)
        for edges,channels in groups:
            if selected<channels:return R.choice(edges)
            selected-=channels
        raise AssertionError('invalid port selection')

def worker(start,end,maxn):
    frozen={};live=0;sum_active=0
    for seed in range(start,end):
        R=random.Random(932812+seed)
        g=PortG()
        while g.e() and g.n()<maxn:g.event(R,0)
        if g.e():
            live+=1
            sum_active+=g.e()
        else:frozen[g.n()]=frozen.get(g.n(),0)+1
    return live,sum_active,frozen

def main(n,maxn):
    t=time.time()
    with ProcessPoolExecutor(max_workers=min(12,os.cpu_count() or 1)) as pool:
        jobs=[pool.submit(worker,i*n//12,(i+1)*n//12,maxn) for i in range(12)]
        chunks=[j.result() for j in jobs]
    live=sum(x[0] for x in chunks)
    sum_active=sum(x[1] for x in chunks)
    frozen={}
    for _,_,d in chunks:
        for n0,k in d.items():frozen[n0]=frozen.get(n0,0)+k
    assert sum(frozen.values())+live==n
    output={'runs':n,'target_nodes':maxn,'alive':live,'fraction':live/n,
            'eligible_given_alive':sum_active/live if live else None,
            'frozen_at_nodes':dict(sorted(frozen.items())),
            'model':'each pair of free distinguishable endpoint ports is an independent equal-hazard microchannel; effective edge hazard=(5-du)*(5-dv)'}
    path=os.path.join(os.path.dirname(__file__),'port_cap5_results.json')
    with open(path,'w') as fp:json.dump(output,fp,indent=2,sort_keys=True)
    print('PORT',n,maxn,'alive',live,'fraction',live/n,'time',round(time.time()-t,3),'seconds; wrote',path)
if __name__=='__main__':
    main(int(sys.argv[1]) if len(sys.argv)>1 else 10000,
         int(sys.argv[2]) if len(sys.argv)>2 else 5000)
