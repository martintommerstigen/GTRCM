#!/usr/bin/env python3
"""Exact-rate class-indexed simulation, locally computed edge hazards, cap5.
This implements the same Markov jump chain as sweep.py without O(e) weighted scans.
"""
from collections import Counter, deque
import random, json, sys, time, math
PAIRS=[(x,y) for x in range(2,5) for y in range(x,5)]
class State:
 def __init__(self):
  self.nei=[{1,2},{0,2},{0,1}]
  self.deg=[2,2,2]
  self.groups={key:[] for key in PAIRS}
  self.lookup={}
  for e in ((0,1),(0,2),(1,2)):self.add(e)
 def category(self,e):
  a,b=e;x=self.deg[a];y=self.deg[b]
  if x>=5 or y>=5:raise ValueError((e,x,y))
  return tuple(sorted((x,y)))
 def add(self,e):
  if e in self.lookup:raise RuntimeError('double-add')
  group=self.category(e);L=self.groups[group]
  self.lookup[e]=(group,len(L));L.append(e)
 def remove(self,e):
  if e not in self.lookup:return
  key,i=self.lookup.pop(e); L=self.groups[key]
  last=L.pop()
  if i<len(L):L[i]=last;self.lookup[last]=(key,i)
 def choose(self,rng,theta):
  if theta==0:
   n=len(self.lookup);k=rng.randrange(n)
   for L in self.groups.values():
    if k<len(L):return L[k]
    k-=len(L)
  z=[];tot=0.0
  for (x,y),L in self.groups.items():
   w=len(L)*float(x*y)**theta
   z.append(((x,y),w));tot+=w
  t=rng.random()*tot
  for key,weight in z:
   t-=weight
   if t<0:
    L=self.groups[key];return L[rng.randrange(len(L))]
  last=next(key for key,w in reversed(z) if w>0)
  L=self.groups[last];return L[rng.randrange(len(L))]
 def birth(self,rng,theta):
  u,v=self.choose(rng,theta)
  affected={(min(w,z),max(w,z)) for z in (u,v) for w in self.nei[z]}
  for x in affected:self.remove(x)
  self.deg[u]+=1;self.deg[v]+=1
  n=len(self.deg);self.deg.append(2);self.nei.append({u,v})
  self.nei[u].add(n);self.nei[v].add(n)
  affected.update(((u,n),(v,n)))
  for x,y in sorted(affected):
   if self.deg[x]<5 and self.deg[y]<5:self.add((x,y))
 def verify(self):
  all_elig=set((u,v) for u in range(len(self.nei)) for v in self.nei[u] if u<v and self.deg[u]<5 and self.deg[v]<5)
  assert all_elig==set(self.lookup) and len(all_elig)==sum(map(len,self.groups.values()))
  for k,L in self.groups.items():
   for i,e in enumerate(L):assert self.lookup[e]==(k,i) and self.category(e)==k
 def n(self):return len(self.deg)
 def e(self):return len(self.lookup)
def run(theta,seed,nmax,checkpoint=(50,100,200,300,500,1000)):
 st=State(); rng=random.Random(seed);stats=[]
 while st.e() and st.n()<nmax:
  st.birth(rng,theta)
  if st.n() in checkpoint:stats.append((st.n(),st.e()))
 st.verify()
 return st.n(),st.e(),Counter(st.deg),stats

def sweep(N=10000,nmax=300):
 result={'samples':N,'max_nodes':nmax,'rule':'per-eligible-edge rate (du*dv)^theta','by_theta':{}}
 for k,theta in enumerate([-1,0,1]):
  freq=Counter(); e_sum=0;alive=0; d5_sum=0;timer=time.time();snapshot={50:[],100:[],200:[],300:[],500:[],1000:[]}
  for seed in range(N):
   n,e,d,records=run(theta,20261027+k*5000000+seed,nmax)
   if e:alive+=1;e_sum+=e;d5_sum+=d[5]
   else:freq[n]+=1
   for key,val in records:snapshot[key].append(val)
  assert alive+sum(freq.values())==N
  out={'N':N,'theta':theta,'survival_fraction':alive/N,'freeze_fraction':1-alive/N,
       'freeze_counts_by_n':dict(sorted(freq.items())), 'e_mean_given_survival':e_sum/alive if alive else None,
       'deg5_mean_given_survival':d5_sum/alive if alive else None,
       'snapshots_e_at_n':{str(k):sum(v)/len(v) for k,v in snapshot.items() if v},
       'elapsed_seconds':time.time()-timer}
  result['by_theta'][str(theta)]=out
  print(theta,'surv',out['survival_fraction'],'mean_e_cond',out['e_mean_given_survival'],'mode',freq.most_common(7),'elapsed',round(out['elapsed_seconds'],3),flush=True)
 with open('monte_carlo_fast.json','w') as f:json.dump(result,f,indent=2,ensure_ascii=False)
 return result

if __name__=='__main__':
 N=int(sys.argv[1]) if len(sys.argv)>1 else 3000
 nmax=int(sys.argv[2]) if len(sys.argv)>2 else 300
 sweep(N,nmax)
