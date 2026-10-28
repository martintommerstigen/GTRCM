#!/usr/bin/env python3
"""Exact 2-site 7bit/site finite-world experiment, all 2^14 microstates.
Shows static invariant source+meter distribution and observer-inclusive
dynamical time correlations can differ. Tests whether the 7x7 projected
Boltzmann linearization is EXACT: no, its memory terms are not generally
zero. No Monte Carlo, no fitted spectral parameters or readout oracle
inside the physically represented dynamics.
Test with both passive and active 7bit gate C0/C1, on periodic two-site
axial toy strip H=1, W=2; important this is NOT a true 2D hex fluid.
"""
import numpy as np,re,json
from collections import Counter
from pathlib import Path
p=Path(__file__).resolve().parent
txt=(p/'hex_collision_tables.cuh').read_text()
tables={z.group(1):np.array([int(x) for x in z.group(2).split(',')],np.int64)
for z in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',txt)}
C0,C1=tables['MIXED'],tables['REVERSE']
v=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1),(0,0)],dtype=int)
b=np.array([[(s>>j)&1 for j in range(6)] for s in range(64)],dtype=int)
i=np.arange(1<<14,dtype=np.int64)
x=i&127;y=(i>>7)&127
in0=x.copy();in1=y.copy()
lut={}
for mode in (0,1):
 tab=np.empty(128,dtype=np.int64)
 for s in range(64):
  for m in range(2):
   if mode==1:
    mm=m^(s&1); ss=int(C1[s] if mm else C0[s])
   else:
    mm=m;ss=int(C0[s])
   tab[s|(m<<6)]=ss|(mm<<6)
 lut[mode]=tab
def step(state,mode):
 xx=state&127; yy=(state>>7)&127
 g0=lut[mode][xx];g1=lut[mode][yy]
 n0=g0&64;n1=g1&64
 for j,(dx,dy) in enumerate(v[:6]):
  mask=1<<j
  if dx==0:
   n0=n0 | (g0&mask)
   n1=n1 | (g1&mask)
  else:
   n0=n0 | (g1&mask)
   n1=n1 | (g0&mask)
 return n0 | (n1<<7)
def N(bit7):
 return np.fromiter((int(x).bit_count() for x in bit7&63),dtype=np.int16,count=len(bit7))
A0=N(x)-N(y)
var0=int(np.dot(A0.astype(np.int64),A0.astype(np.int64)))
assert var0>0
results={}
for mode in (0,1):
 F=step(i,mode)
 assert len(np.unique(F))==len(i)
 assert np.array_equal(np.sort(F),i)
 assert np.array_equal(N(F&127)+N((F>>7)&127),N(x)+N(y))
 # Exact uniform measure, full finite world's distribution invariant
 # and for arbitrary p equilibrium weight depends only on Ntotal.
 z=i.copy()
 exact=[]
 for t in range(41):
  A=N(z&127)-N((z>>7)&127)
  corr=int(np.dot(A.astype(np.int64),A0.astype(np.int64)))
  exact.append(corr/var0)
  z=F[z]
 # exact cycle lengths / finite recurrence
 visited=np.zeros(len(i),dtype=bool)
 lengths=Counter()
 for s in range(len(i)):
  if visited[s]:continue
  cur=s;ell=0
  while not visited[cur]:
   visited[cur]=True;ell+=1;cur=int(F[cur])
  assert cur==s
  lengths[ell]+=1
 # Projected local 7x7 Boltzmann J at p=.5
 input_arr=np.array([[int((state>>j)&1) for j in range(7)] for state in range(128)])
 output_arr=np.array([[int((lut[mode][state]>>j)&1) for j in range(7)] for state in range(128)])
 mean=np.array([.5]*7)
 J=((output_arr-mean).T@(input_arr-mean))/128/.25
 D=np.diag(np.array([(-1.)**abs(j) for j in v[:,0]],float))
 U=D@J
 l=np.array([1,1,1,1,1,1,0],float)
 r=l.copy()
 closure=[]
 vec=r.copy()
 for t in range(41):
  closure.append(float(l@vec/6))
  vec=U@vec
 differences=np.array(exact)-np.array(closure)
 first=next((k for k,z in enumerate(differences) if abs(z)>1e-12),None)
 print('LAW',mode,'WORLD_STATES',len(i),'MICROBIJECTION_PASS','C0_VARIANTS',len(np.unique(F)),
       'PERIOD_HISTOGRAM',dict(sorted(lengths.items())))
 print('FULL_EXACT_LINEAR_AUTOCORR_FIRST16',[(t,round(exact[t],9)) for t in range(16)])
 print('PROJECTED_J_AUTOCORR_FIRST16',[(t,round(closure[t],9)) for t in range(16)])
 print('FIRST_PROJECTION_FAILURE',first,'value',(differences[first] if first is not None else 0))
 print('AT_20_EXACT',exact[20],'PROJECTED',closure[20],'RESIDUAL',differences[20])
 assert first is not None
 results[str(mode)]={'cycle_length_distribution':dict(lengths),'exact_normalized':exact,
                     'single_site_projected_closure':closure,
                     'first_failure':first,'first_failure_residual':float(differences[first])}
out=p/'gtrcm_two_site_exact_reversible_projection_memory_results.json'
out.write_text(json.dumps({'status':'REP/DER/DEM/NEG; 1x2 periodic strip finite toy',
    'world_microstates':16384,
    'full_local_equilibrium_identical_both_dynamics':True,
    'world_trajectory_bijective_both':True,'results':results},indent=2))
print('PASS exact 2site all-state temporal correlation and first projection-memory mismatch, no sampling')
