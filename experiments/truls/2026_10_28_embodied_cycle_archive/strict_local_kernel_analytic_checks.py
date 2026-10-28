#!/usr/bin/env python3
from pathlib import Path
"""Analytic positivity interval, signed/signless incidence duality and exact
derivative of endogenously physically-latched source-before-clock protocol.
Source 64-state physically reversible dynamics, extension has explicitly
prepared irreversible latch: not claimed same equilibrium after intervention.
"""
import sympy as sp
import json
from reciprocal_observer_holonomy_law_family import All,Ix,local_events,E
from fixed_local_escape_kinetic_kernel import orbits,edges,move_orbits,edge_list
from strict_local_fixed_exit_kernel import N,edge_to_orb
from strict_local_detector_exact import rateQ

d0,d1=(None,None)
vec=N[0]
bounds=[]
for orb_id,orb in enumerate(orbits):
 d=sp.Rational(0) if orb_id not in move_orbits else vec[move_orbits.index(orb_id)]
 if d==0:continue
 r=sp.Rational(edges[orb[0]][1])
 assert r>0
 bounds.append((-r/d,d,len(orb),orb_id,r))
lower=max(x[0] for x in bounds if x[1]>0)
upper=min(x[0] for x in bounds if x[1]<0)
assert lower<0<upper
print('STRICT-POSITIVITY-INTERVAL',lower,upper, 'all rate pairs remain bidirectional positive')
assert lower<=sp.Rational(-1,10) and upper>=sp.Rational(1,10)

# Graph of physical events: 64 vertices, 104 unoriented transitions.
V=len(All);Ephys=len(edge_list)
B=sp.zeros(V,Ephys);J=sp.zeros(V,Ephys)
for e,(i,j) in enumerate(edge_list):
 assert i!=j
 B[i,e]=B[j,e]=1
 J[i,e]=-1;J[j,e]=1
 assert ((All[i][1].bit_count()+All[i][2])&1) != ((All[j][1].bit_count()+All[j][2])&1)
assert B.rank()==J.rank()==63
assert Ephys==104
print('INCIDENCE',{'N':V,'M':Ephys,'signless_rank':B.rank(),
                    'signed_rank':J.rank(),'two_cycle_dim':Ephys-63,
                    'signless_fixed_exit_freedom':Ephys-63})
# Derivative first detector physical winner protocol (analytical 24 transient states)
T=[i for i,(p,m,c) in enumerate(All) if c==0 and p!=1]
ix={v:k for k,v in enumerate(T)}
n=len(T)
def reduced(eps):
 Q=rateQ(eps)
 A=sp.zeros(n);b=sp.zeros(n,1)
 for row,i in enumerate(T):
  A[row,row]=-Q[i,i]
  for j in range(V):
   if i==j or not Q[i,j]:continue
   if All[j][0]==1:b[row]+=Q[i,j]
   elif All[j][2]==1:pass
   else:A[row,ix[j]]-=Q[i,j]
 return A,b
A0,b0=reduced(sp.Rational(0))
A1,b1=reduced(sp.Rational(1,10))
Ader=10*(A1-A0);bder=10*(b1-b0)
f0=A0.LUsolve(b0)
fprime=A0.LUsolve(bder-Ader*f0)
triangle=sum(1<<j for j,(u,v) in enumerate(E) if u!=0 and v!=0)
out=[]
for label,mask in [('blank',0),('triangle',triangle)]:
 i=ix[Ix[(0,mask,0)]]
 row={'initial_physical_archive':label,'P0':str(f0[i]),'Pprime0':str(fprime[i]),
  'Pprime0_float':float(fprime[i])}
 assert fprime[i]!=0
 out.append(row)
 print('PHYSICAL-LATCH-SENSITIVITY',row,flush=True)

dest=str(Path(__file__).with_suffix(".json"))
with open(dest,'w') as f:json.dump({'positivity_open_interval':[str(lower),str(upper)],
  'Nphysical':V,'Mphysical':Ephys,'orient_cycle_dimension':41,'signless_rate_kernel_dimension':41,
  'equal_all_microstate_exit_under_1dim_local_symmetric_clock_fixed_family':True,
  'prepared_record_sensitivity':out},f,indent=2)
print('PASS 64-state physical event graph topological duality; exact nonzero detector derivative; SAVED',dest)
