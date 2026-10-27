#!/usr/bin/env python3
# Truls cap5 local stochastic birth tests; branch Vilde credit in README.
import random, json, math, time, sys
from concurrent.futures import ProcessPoolExecutor
from collections import Counter
PAIRS=[(i,j) for i in range(2,5) for j in range(i,5)]
class G:
 def __init__(self):
  self.N=[{1,2},{0,2},{0,1}];self.d=[2,2,2]
  self.groups={k:[] for k in PAIRS};self.lookup={}
  for e in [(0,1),(0,2),(1,2)]:self.add(e)
 def add(self,e):
  k=tuple(sorted((self.d[e[0]],self.d[e[1]])))
  L=self.groups[k];self.lookup[e]=(k,len(L));L.append(e)
 def remove(self,e):
  if e not in self.lookup:return
  k,i=self.lookup.pop(e);L=self.groups[k];v=L.pop()
  if i<len(L):L[i]=v;self.lookup[v]=(k,i)
 def choose(self,R,theta):
  if theta==0:
   j=R.randrange(len(self.lookup))
   for L in self.groups.values():
    if j<len(L):return L[j]
    j-=len(L)
  else:
   pairs=[];tot=0.
   for k,L in self.groups.items():
    w=len(L)*(k[0]*k[1])**theta
    pairs.append((k,w));tot+=w
   x=R.random()*tot
   for k,w in pairs:
    x-=w
    if x<0:return R.choice(self.groups[k])
  raise RuntimeError('selection')
 def event(self,R,theta):
  a,b=self.choose(R,theta)
  affected={(min(z,w),max(z,w)) for z in (a,b) for w in self.N[z]}
  for e in affected:self.remove(e)
  self.d[a]+=1;self.d[b]+=1;n=len(self.d)
  self.d.append(2);self.N.append({a,b});self.N[a].add(n);self.N[b].add(n)
  for e in [(a,n),(b,n)]:affected.add(e)
  for u,v in sorted(affected):
   if self.d[u]<5 and self.d[v]<5:self.add((u,v))
 def e(self):return len(self.lookup)
 def n(self):return len(self.d)
def work(job):
 theta,first,last,maxn=job
 death=Counter();surv=0;sum_e=0;sum_d5=0;snapshot={100:[0,0],300:[0,0],1000:[0,0]}
 for seed in range(first,last):
  R=random.Random(20261027+theta*100000000+seed);g=G()
  while g.e() and g.n()<maxn:
   g.event(R,theta)
   n=g.n()
   if n in snapshot:
    snapshot[n][0]+=g.e();snapshot[n][1]+=1
  if g.e():surv+=1;sum_e+=g.e();sum_d5+=g.d.count(5)
  else:death[g.n()]+=1
 return death,surv,sum_e,sum_d5,snapshot
def main():
 N=int(sys.argv[1]) if len(sys.argv)>1 else 2000
 MAX=int(sys.argv[2]) if len(sys.argv)>2 else 1000
 jobs=[]
 for th in [-1,0,1]:
  for i in range(12):
   a=N*i//12;b=N*(i+1)//12
   jobs.append((th,th*0+a,th*0+b,MAX))
 t=time.time();results={}
 with ProcessPoolExecutor(max_workers=12) as pool:
  futures=[pool.submit(work,j) for j in jobs]
  for ti,th in enumerate([-1,0,1]):
   D=Counter();active=E=d5=0;sn={100:[0,0],300:[0,0],1000:[0,0]}
   for f in futures[ti*12:(ti+1)*12]:
    dc,s,e,dd,snap=f.result()
    D.update(dc);active+=s;E+=e;d5+=dd
    for k,v in snap.items():sn[k][0]+=v[0];sn[k][1]+=v[1]
   res={'runs':N,'alive_at_max':active,'alive_fraction':active/N,'dead_counts':dict(sorted(D.items())),
        'dead_fraction':1-active/N,'e_mean_survivors':E/active if active else None,
        'deg5_mean_survivors':d5/active if active else None,
        'mean_e_by_stage':{str(k):v[0]/v[1] for k,v in sn.items() if v[1]}}
   results[str(th)]=res
   print('theta',th,'alive',active,'dead%',round(100*(1-active/N),3),'E|surv',round(res['e_mean_survivors'],3),'elapsed',round(time.time()-t,2),flush=True)
 dest='remote_sweep.json'
 with open(dest,'w') as f:json.dump({'seed':20261027,'N':N,'max_nodes':MAX,'results':results,'law':'rate=(d_u*d_v)^theta, independently competing local hazards'},f,indent=2)
 print('SAVED',dest,flush=True)
if __name__=='__main__':main()