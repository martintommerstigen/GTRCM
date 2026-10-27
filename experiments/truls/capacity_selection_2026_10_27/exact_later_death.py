#!/usr/bin/env python3
"""Exact rational death probability through 9 births (up to 12 vertices)
in original Vilde cap5-copy-birth model, no approximate Monte Carlo.
"""
from collections import defaultdict,Counter
from fractions import Fraction as F
from time import perf_counter
import json
G0=frozenset(((0,1),(0,2),(1,2)))
def eligible(G):
 d=Counter(x for e in G for x in e)
 return tuple(e for e in G if d[e[0]]<5 and d[e[1]]<5)
def child(G,edge):
 n=3+(len(G)-3)//2 # since m=2n-3 => n=(m+3)//2
 return G | frozenset(((edge[0],n),(edge[1],n)))
def lethal_edges(G,a):
 d=Counter(x for e in G for x in e);a_deg=Counter(x for e in a for x in e);total=len(a)
 return tuple(e for e in a if d[e[0]]==4 and d[e[1]]==4 and a_deg[e[0]]+a_deg[e[1]]==total+1)

T=perf_counter();P={G0:F(1)};stage=[]
for n in range(3,12):
 active=sum((p for g,p in P.items() if eligible(g)),F(0))
 nxt_death=sum((p*F(len(lethal_edges(g,a)),len(a)) for g,p in P.items() if (a:=eligible(g))),F(0))
 stage.append({'n':n,'states':len(P),'active':str(active),'p_new_death_next_birth':str(nxt_death),'approx_new_death':float(nxt_death),'elapsed':round(perf_counter()-T,3)})
 print(stage[-1],flush=True)
 if n==11:break
 Q=defaultdict(F)
 for g,p in P.items():
  a=eligible(g)
  if not a:Q[g]+=p;continue
  v=p/len(a)
  for e in a:Q[child(g,e)]+=v
 P=dict(Q)
with open('exact_later_death.json','w') as f:json.dump(stage,f,indent=2)
print('DONE',perf_counter()-T,flush=True)
