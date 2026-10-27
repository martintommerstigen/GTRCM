#!/usr/bin/env python3
import sys, json, time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from capacity_sweep import work
GRID=[-2,-1,-0.5,0,0.25,0.5,0.75,1,1.25,1.5,2]
def main():
 N=int(sys.argv[1]) if len(sys.argv)>1 else 1500
 maxn=int(sys.argv[2]) if len(sys.argv)>2 else 5000
 jobs=[(th,j*N//12,(j+1)*N//12,maxn) for th in GRID for j in range(12)]
 T=time.time();out=[]
 with ProcessPoolExecutor(max_workers=12) as pool:
  tasks=[pool.submit(work,j) for j in jobs]
  for i,th in enumerate(GRID):
   dead=Counter();alive=0;esum=d5sum=0;sn={100:[0,0],300:[0,0],1000:[0,0]}
   for t in tasks[12*i:12*(i+1)]:
    d,a,e,d5,s=t.result();dead.update(d);alive+=a;esum+=e;d5sum+=d5
    for k,p in s.items():sn[k][0]+=p[0];sn[k][1]+=p[1]
   row={'theta':th,'samples':N,'live_final':alive,'survival':alive/N,
    'death_cdf':{str(n):sum(v for k,v in dead.items() if k<=n)/N for n in [6,12,25,100,300,1000,maxn]},
    'e_given_survival':esum/alive if alive else None,
    'e_mid':{str(k):v[0]/v[1] for k,v in sn.items() if v[1]}}
   out.append(row)
   print('THETA',th,'survival',round(row['survival'],4),'e',round(row['e_given_survival'] or 0,2),'s1000',row['death_cdf']['1000'],'elapsed',round(time.time()-T,1),flush=True)
 path='theta_grid.json'
 with open(path,'w') as f:json.dump({'N':N,'maxn':maxn,'results':out},f,indent=2)
 print('SAVED',path)
if __name__=='__main__':main()