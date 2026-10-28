#!/usr/bin/env python3
from pathlib import Path
"""EXACT stronger no-go: TWO locally implementable, source+archive+clock physically
reciprocal reversible laws with the same rate of leaving EVERY FULL microstate,
same physical clock rates, same S3 symmetry, same stationary distribution.
An additional physically prepared detector at node1 and winner-latch distinguishes.
Critical note: the latch protocol itself needs preparation/reset and is NOT claimed
to preserve closed equilibrium detailed balance. It physically records an event
rather than granting an outside analyst a stopping-time oracle.
"""
import sympy as sp,json,numpy as np
from fractions import Fraction
from reciprocal_observer_holonomy_law_family import All,Ix,local_events,E
from fixed_local_escape_kinetic_kernel import edges,orbits,move_orbits
from strict_local_fixed_exit_kernel import N,edge_to_orb
assert len(N)==1
kernel=N[0]
delta={}
for orbit_id,orb in enumerate(orbits):
 d=kernel[move_orbits.index(orbit_id)] if orbit_id in move_orbits else sp.Rational(0)
 for edge in orb:delta[edge]=sp.Rational(d)
assert len(delta)==104
def rateQ(eps):
 Q=sp.zeros(64,64)
 for i,s in enumerate(All):
  for dest,base,kind in local_events(s,eta=1):
   j=Ix[dest];pair=tuple(sorted((i,j)))
   r=sp.Rational(base)+eps*delta[pair]
   assert r>0,(s,dest,base,eps,delta[pair])
   Q[i,j]+=r
   Q[i,i]-=r
 assert Q==Q.T
 assert all(sum(Q.row(i))==0 for i in range(64))
 return Q
def first_detector(Q,m0=0):
 # observer physically preps local vertex1 detector and clock at source root0.
 # Gate: first physical ENTRY to vertex 1 latches winner=SOURCE; first local
 # clock flip (only at p0) latches winner=CLOCK. Other events keep latch=0.
 # The full new measuring extension is not detailed-balanced after latching.
 X=[i for i,(p,m,c) in enumerate(All) if c==0 and p!=1]
 ix={v:j for j,v in enumerate(X)}
 A=sp.zeros(len(X));B=sp.zeros(len(X),1)
 for idx_i,i in enumerate(X):
  A[idx_i,idx_i]=-Q[i,i]
  for j in range(64):
   if i==j or Q[i,j]==0:continue
   p,m,c=All[j]
   if p==1:B[idx_i]+=Q[i,j]
   elif c==1 and p==0:pass
   else:
    assert j in ix,(All[i],All[j])
    A[idx_i,ix[j]]-=Q[i,j]
 x=A.LUsolve(B)
 return x[ix[Ix[(0,m0,0)]]],len(X)
def main():
 res=[]
 base=rateQ(sp.Rational(0))
 epsilons=(sp.Rational(-1,10),sp.Rational(0),sp.Rational(1,10))
 root=Ix[(0,0,0)]
 for eps in epsilons:
  Q=rateQ(eps)
  assert all(Q[i,i]==base[i,i] for i in range(64))
  assert all(Q[i,j]==base[i,j] for i in range(64) for j in range(64)
             if All[i][0]==All[j][0]) # all physical clock flip links identical
  assert sum(-Q[i,i] for i in range(64))/64==sp.Rational(15,4)
  pblank,n=first_detector(Q,0)
  triangle=sum(1<<j for j,(a,b) in enumerate(E) if a!=0 and b!=0)
  phidden,_=first_detector(Q,triangle)
  spectrum=np.linalg.eigvalsh(np.array(Q,dtype=float))
  gap=-spectrum[-2]
  sample={
    "epsilon":str(eps),"sampled_lambda_microstate_root":str(-Q[root,root]),
    "all_64_microstate_total_exit_rates_equal":True,
    "all_8_physical_clock_edges_fixed":True,
    "full_64_state_uniform_stationary":True,
    "same_physical_rooted_S3_and_strict_locality":True,
    "detector_target":"physically prepared vertex 1, first arrival writes actual source-winner bit",
    "clock":"first root-local physical clock bit flip writes actual clock-winner bit",
    "exact_detector_before_clock_blank":str(pblank),
    "exact_detector_before_clock_hidden_triangle":str(phidden),
    "floating_blank":float(pblank),"floating_hidden":float(phidden),
    "normalized_spectral_gap":float(gap)/(15/4),
    "transient_markov_states":n
  };res.append(sample)
  print('PASS SAME FULL MICROSTATE EXIT',sample,flush=True)
 assert res[0]["exact_detector_before_clock_blank"]!=res[-1]["exact_detector_before_clock_blank"]
 out=str(Path(__file__).with_name("strict_local_detector_exact_results.json"))
 with open(out,'w') as f:json.dump(res,f,indent=2)
 print('PASS exact stronger law-selection theorem: same EACH-state exit, rooted S3, local clock, equilibrium, yet physically latched detector differs; SAVED',out)
if __name__=="__main__":main()
