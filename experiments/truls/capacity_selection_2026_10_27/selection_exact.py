#!/usr/bin/env python3
"""Exact source-audited cap=5 edge-copy birth experiment.
Original graph model credited to Vilde Rolf; independent
local-hazard realization, extinction and drift calculations.
Numerical time is an auxiliary sampling coordinate, never ontological time.
"""
from collections import Counter,defaultdict
from fractions import Fraction as F
from math import factorial
import json, sys, time
K=5
start=frozenset(((0,1),(0,2),(1,2)))
def dgs(G):
 d=Counter()
 for x,y in G:d[x]+=1;d[y]+=1
 return d
def elig(G):
 d=dgs(G)
 return tuple(sorted(e for e in G if d[e[0]]<K and d[e[1]]<K))
def born(G,x):
 n=max(max(e) for e in G)+1
 return G | frozenset(((x[0],n),(x[1],n)))
def h1(G):
 d=dgs(G); n0=set();n1=set()
 for u,v in G:
  if u==0:n0.add(v)
  if v==0:n0.add(u)
  if u==1:n1.add(v)
  if v==1:n1.add(u)
 return (len(G),d[0],d[1],len(n0&n1))
def h2(G):
 e=elig(G)
 return h1(G)+(len(e),sum(0 in a for a in e),sum(1 in a for a in e),int((0,1) in e))
def details(G):
 d=dgs(G); a=elig(G); z=Counter(x for ed in a for x in ed)
 ss=sum(d[u]==K-1 and d[v]==K-1 for u,v in a)
 s1=sum(z[v] for v in z if d[v]==K-1)
 s2=sum(z[v]**2 for v in z if d[v]==K-1)
 return {'e':len(a),'s1':s1,'s2':s2,'ss':ss,'d':d,'a':z}
def step_by_theorem(G,u,v):
 d=details(G);e=d['e'];z=d['a']; D=d['d']
 U=int(D[u]==K-1);V=int(D[v]==K-1)
 return e+2-U-V-(U*z[u]+V*z[v]-U*V)
def pred_drift(G):
 q=details(G)
 if not q['e']:return F(0)
 return F(2*q['e']-q['s1']-q['s2']+q['ss'],q['e'])
def brute_drift(G):
 a=elig(G)
 if not a:return F(0)
 return F(sum(len(elig(born(G,e)))-len(a) for e in a),len(a))
def p_ext(G):
 a=elig(G)
 return F(sum(not elig(born(G,x)) for x in a),len(a)) if a else F(1)
def tprob(G,obs):
 a=elig(G)
 if not a:return {('ABSORB',):F(1)}
 c=Counter(obs(born(G,x)) for x in a)
 return {k:F(v,len(a)) for k,v in c.items()}
def totalvar(p,q):return sum((abs(p.get(k,0)-q.get(k,0)) for k in (p.keys()|q.keys())),F(0))/2
E1=frozenset(((0,1),(0,2),(0,3),(0,4),(1,2),(2,3),(2,4)))
E2=frozenset(((0,1),(0,2),(0,3),(0,4),(1,2),(2,3),(3,4)))
assert h2(E1)==h2(E2)==(7,4,2,1,7,4,2,1)
assert len(elig(E1))==len(elig(E2))==7
assert pred_drift(E1)==F(-25,7)
assert pred_drift(E2)==F(-6,7)
assert p_ext(E1)==F(1,7) and p_ext(E2)==F(0)
assert E1==born(born(start,(0,2)),(0,2))
assert E2==born(born(start,(0,2)),(0,3))
# Distribution of E after third birth
for G in [E1,E2]:
 for x in elig(G):
  assert step_by_theorem(G,*x)==len(elig(born(G,x)))
 assert pred_drift(G)==brute_drift(G)

# Enumerate reachable states and exact probability laws (uniform embedded jump chain)
dist={start:F(1)}; stage=[]; samples=[]
for n in range(3,12):
 active=sum((p for G,p in dist.items() if elig(G)),F(0));dead=1-active
 if dist:
  e_expect=sum((p*len(elig(G)) for G,p in dist.items()),F(0))
  if active:
   active_e=e_expect/active
  else:active_e=0
 else:active_e=0
 row={'vertices':n,'states':len(dist),'active_prob':str(active),'dead_prob':str(dead),'E_eligible':str(e_expect),'E_eligible_active':str(active_e),'dead_float':float(dead),'E_eligible_float':float(e_expect)}
 stage.append(row)
 print('STAGE',row,flush=True)
 if n==11:break
 nxt=defaultdict(F)
 for G,p in dist.items():
  a=elig(G)
  if not a:
   nxt[G]+=p
  else:
   aweight=p/len(a)
   for edge in a:nxt[born(G,edge)]+=aweight
 dist=dict(nxt)
 if n==5:
  # state size expected (trivial), next extinction risk exactly 1/35
  pass
assert stage[2]['states']==15
assert stage[3]['dead_prob']=='1/35',stage[3]
# dynamic conditional rate hazard from SAME graph law at E1/E2
# local per-edge hazard c=1, prob anchor0 fires a0/e;
# prob catastrophic next e'=0 differs while all h2 observed data same.
# Cross-probe: immediate allocation to new eligible-edge budget
assert sum((F(len(elig(born(E1,x))),len(elig(E1))) for x in elig(E1)),F(0))==F(24,7)
assert sum((F(len(elig(born(E2,x))),len(elig(E2))) for x in elig(E2)),F(0))==F(43,7)
result={'assumptions':{'cap':K,'initial_graph':sorted(start),'chosen_edge_rule':'equal local exponential hazard, embedded uniform jump chain'},
 'exact_theorem':'e_next=e+2-Iu-Iv-Iu*a_u-Iv*a_v+Iu*Iv ; E_delta_e=(2e-S1-S2+SS)/e',
 'witness':{'h2':h2(E1),'GA':sorted(E1),'GB':sorted(E2),'locally_possible_births':len(elig(E1)),
   'e_next_A':{str(k):v for k,v in sorted(Counter(len(elig(born(E1,x))) for x in elig(E1)).items())},
   'e_next_B':{str(k):v for k,v in sorted(Counter(len(elig(born(E2,x))) for x in elig(E2)).items())},
   'mean_e_A':str(7+pred_drift(E1)),'mean_e_B':str(7+pred_drift(E2)),
   'p_death_A':str(p_ext(E1)),'p_death_B':str(p_ext(E2)),
   'TV_e_next':str(totalvar(tprob(E1,lambda G:len(elig(G))),tprob(E2,lambda G:len(elig(G))))),
   'TV_h2_next':str(totalvar(tprob(E1,h2),tprob(E2,h2)))},
 'stage':stage}
with open('results_exact.json','w') as f:json.dump(result,f,indent=2,ensure_ascii=False)
print('WITNESS',json.dumps(result['witness'],ensure_ascii=False),flush=True)
print('PASS',flush=True)
