#!/usr/bin/env python3
"""Strong cross-branch no-go with RECIPROCAL, LOCAL physical observer:
- moving one physical excitation changes physical edge register on crossing;
- archive bits on adjacent bonds change later transport rate;
- physical root-clock flips only when source excitation is at root;
- clock bit itself changes later source-edge rates, only at root-incidence.
- All transitions are involutive, conservative, and uniform detailed-balanced;
- same full stationary physical state, mean source and clock activity for eta=0..;
- yet different internal source-before-clock probabilities.
No external instrument or primordial time in the represented event grammar.
"""
from fractions import Fraction
from collections import deque
from math import sqrt
import json,random,math
import numpy as np
from cycle_archive_feedback import E,inc,states,idx

All=[(p,m,c) for p,m in states for c in (0,1)]
Ix={s:i for i,s in enumerate(All)}
assert len(All)==64
hidden=sum(1<<j for j,(u,v) in enumerate(E) if 0 not in (u,v))

def local_events(state,eta,zeta=1,clock_rate=3):
 p,m,c=state
 scale=Fraction(1,1)/(1+2*eta)/(1+Fraction(zeta,4))
 options=[]
 for e in inc[p]:
  u,v=E[e];q=v if u==p else u
  t=sum(bool(m>>f&1) and bool(set(E[f])&set((u,v)))
       for f in range(len(E)) if f!=e)
  w=scale*(1+eta*t)
  if 0 in (u,v):w*=1+zeta*c
  options.append(((q,m^(1<<e),c),w,'move'))
 if p==0:options.append(((p,m,c^1),Fraction(clock_rate),'clock'))
 return options

def audit(eta):
 n=len(All);Q=[[Fraction(0) for j in range(n)] for i in range(n)]
 for i,s in enumerate(All):
  for dest,w,k in local_events(s,eta):
   j=Ix[dest];Q[i][j]+=w;Q[i][i]-=w
 assert all(sum(r)==0 for r in Q)
 assert all(Q[i][j]==Q[j][i] for i in range(n) for j in range(n))
 seen={0};stack=[0]
 while stack:
  v=stack.pop()
  for j in range(n):
   if j not in seen and Q[v][j]>0:seen.add(j);stack.append(j)
 assert len(seen)==64
 total=sum(-Q[i][i] for i in range(n))/n
 sources=sum(sum(w for x,w,k in local_events(s,eta) if k=='move') for s in All)/n
 clocks=sum(sum(w for x,w,k in local_events(s,eta) if k=='clock') for s in All)/n
 assert total==Fraction(15,4) and sources==3 and clocks==Fraction(3,4),(eta,total,sources,clocks)
 # importantly clock flip changes later local source rate:
 for m in (0,hidden):
  x=sum(w for x,w,k in local_events((0,m,0),eta) if k=='move')
  y=sum(w for x,w,k in local_events((0,m,1),eta) if k=='move')
  assert y==2*x
 eigen=np.linalg.eigvalsh(np.array([[float(z) for z in row] for row in Q]))
 assert abs(eigen[-1])<1e-9 and eigen[-2]<0
 return float(-eigen[-2]/float(total))


def root_symmetry_audit(eta):
 from itertools import permutations
 # Root is a PHYSICALLY PREPARED clock location; its symmetry stabilizer is S3.
 for perm in permutations((1,2,3)):
  mapping={0:0,1:perm[0],2:perm[1],3:perm[2]}
  edge_dst={i:E.index(tuple(sorted((mapping[u],mapping[v])))) for i,(u,v) in enumerate(E)}
  def transformed(st):
   p,m,c=st
   return mapping[p],sum((1<<edge_dst[i]) for i in range(6) if m>>i&1),c
  for state in All:
   a={transformed(st):(rate,kind) for st,rate,kind in local_events(state,eta)}
   b={st:(rate,kind) for st,rate,kind in local_events(transformed(state),eta)}
   assert a==b,(eta,perm,state,a,b)
 return 6*len(All)

def sampler(events,R):
 z=sum(float(w) for _,w,k in events)
 x=R.random()*z
 for st,w,k in events:
  if x<float(w):return k
  x-=float(w)
 raise AssertionError

def main():
 # A purely physical closed walk prepares the remote cycle archive.
 route=[0,1,2,3,1,0]
 mask=0
 for x,y in zip(route,route[1:]):
  mask ^= 1<<E.index(tuple(sorted((x,y))))
 assert mask==hidden and route[0]==route[-1]==0
 rng=random.Random(10282026);out=[]
 for eta in (0,1,2):
  gap=audit(eta)
  assert root_symmetry_audit(eta)==384
  test=[]
  for m in (0,hidden):
   for c in (0,1):
    origin=(0,m,c)
    events=local_events(origin,eta)
    source=sum(w for x,w,k in events if k=='move')
    clk=sum(w for x,w,k in events if k=='clock')
    expected=source/(source+clk)
    N=100000
    successes=sum(sampler(events,rng)=='move' for _ in range(N))
    tol=5*math.sqrt(float(expected)*(1-float(expected))/N)
    assert abs(successes/N-float(expected))<tol
    row=dict(archive='hidden_triangle' if m else 'blank',physical_clock_bit=c,
       local_exit_rate=str(source),physical_clock_rate=str(clk),
       exact_exit_before_internal_clock=str(expected),
       empirical=successes/N,trials=N)
    test.append(row)
    print('PASS',eta,row,flush=True)
  out.append(dict(eta=eta,rate_scale=str(Fraction(4,5*(1+2*eta))),
    clock_backreaction_zeta=1,mean_source_activity='3',
    mean_clock_activity='3/4',mean_total_activity='15/4',
    stationary_distribution='uniform on all 64 physical reachable microstates',
    normalized_spectral_gap=gap,conditional_internal_probe=test))
 path='/home/martin/Dokumenter/GTRCM_Truls_2026_10_28/reciprocal_observer_holonomy_law_family_results.json'
 with open(path,'w') as f:json.dump(out,f,indent=2)
 print('PASS 3 complete reversible physically reciprocal source/memory/clock microgenerators; total',sum(t['trials'] for x in out for t in x['conditional_internal_probe']),'Greg-independent events; SAVED',path,flush=True)
if __name__=='__main__':main()
