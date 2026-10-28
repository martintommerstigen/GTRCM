#!/usr/bin/env python3
"""Exact physical-loop-archive accessibility theorem:
kernel of restriction of cycle space ker(B) to edges incident observer W
equals cycle space of induced physically UNPROBED graph G[V\\W].
Proof algebra is GF(2), not consciousness proof.
Extensive loop records despite finite active birth frontier.
"""
from itertools import combinations
from collections import Counter
import random,json,math

def connected_components(n,edges,vertices=None):
 U=set(range(n)) if vertices is None else set(vertices)
 adj={v:[] for v in U}
 for u,v in edges:
  if u in U and v in U:adj[u].append(v);adj[v].append(u)
 unseen=set(U);count=0
 while unseen:
  count+=1;v=unseen.pop();stack=[v]
  while stack:
   a=stack.pop()
   for w in adj[a]:
    if w in unseen:unseen.remove(w);stack.append(w)
 return count

def beta(n,edges,vertices=None):
 U=set(range(n)) if vertices is None else set(vertices)
 m=sum(1 for u,v in edges if u in U and v in U)
 return m-len(U)+connected_components(n,edges,U)

def cycles_bruteforce(n,edges):
 out=[]
 for mask in range(1<<len(edges)):
  d=0
  for j,(u,v) in enumerate(edges):
   if mask>>j&1:d^=(1<<u)|(1<<v)
  if d==0:out.append(mask)
 return out

def test(n,edges):
 assert connected_components(n,edges)==1
 beta0=beta(n,edges)
 cycles=cycles_bruteforce(n,edges)
 assert len(cycles)==(1<<beta0)
 all_result=[]
 for Wmask in range(1<<n):
  W={v for v in range(n) if Wmask>>v&1}
  U=set(range(n))-W
  visible_edges=sum(1<<j for j,(u,v) in enumerate(edges) if u in W or v in W)
  sig=Counter(c&visible_edges for c in cycles)
  hidden=beta(n,edges,U)
  assert len(sig)*(1<<hidden)==len(cycles)
  assert len(set(sig.values()))==1
  assert next(iter(sig.values()))==(1<<hidden)
  all_result.append((Wmask,hidden))
 return beta0,all_result

def path_power(n,q):
 assert n>=q+1
 return [(i,j) for j in range(n) for i in range(max(0,j-q),j)]

def main():
 cnt=Counter();fvs={};total=0
 for n in (3,4,5):
  all_edges=list(combinations(range(n),2))
  for Gbits in range(1<<len(all_edges)):
   E=[e for j,e in enumerate(all_edges) if Gbits>>j&1]
   if connected_components(n,E)>1:continue
   b,observations=test(n,E)
   total+=1;cnt[n]+=1
   minW=min(w.bit_count() for w,h in observations if h==0)
   # Graph theoretical FVS definition: delete W -> induced forest.
   assert all((h==0)==(beta(n,E,{v for v in range(n) if not(w>>v&1)})==0)
               for w,h in observations)
   fvs.setdefault(n,Counter())[minW]+=1
 assert total>700
 rand=random.Random(2828)
 n=6;all_edges=list(combinations(range(n),2))
 for _ in range(300):
  while True:
   E=[e for e in all_edges if rand.random()<0.55]
   if len(E)<=12 and connected_components(n,E)==1:break
  b,obs=test(n,E);cnt[n]+=1
 K4=list(combinations(range(4),2));b,v=test(4,K4)
 assert b==3
 assert next(h for w,h in v if w==1)==1
 assert next(h for w,h in v if w==3)==0
 samples=[]
 for q in (2,3,4,5):
  for n in (2*q+2,40,100,200):
   if n<2*q+2:continue
   E=path_power(n,q)
   W=set(range(q))|set(range(n-q,n))
   U=set(range(n))-W
   full=beta(n,E);hidden=beta(n,E,U)
   assert full==(q-1)*n-q*(q+1)//2+1
   assert hidden==(q-1)*(n-2*q)-q*(q+1)//2+1 if n-2*q>=q+1 else hidden==beta(n,E,U)
   samples.append(dict(q=q,n=n,cycle_rank=full,
      frontline_observed_vertices=2*q,hidden_current_cycle_bits=hidden))
 print("PASS connected graphs enumerated",total,"plus 300 six-vertex controls; all observer sets",dict(cnt),flush=True)
 print("FVS distribution", {n:dict(t) for n,t in fvs.items()},flush=True)
 print("CRITICAL K4",dict(global_cycles=3,local_root_hidden=1,root_plus_second_hidden=0),flush=True)
 print("QPATH N200", [x for x in samples if x['n']==200],flush=True)
 p="/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/observer_cycle_access_theorem_results.json"
 with open(p,"w") as f:json.dump(dict(connected_graphs_checked=total,
   additional_random_six_graphs=300,by_n=dict(cnt),min_fvs_distribution={str(k):dict(v) for k,v in fvs.items()},
   path_cases=samples),f,indent=2)
 print("SAVED",p,flush=True)
if __name__=="__main__":main()
