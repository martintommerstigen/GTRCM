#!/usr/bin/env python3
"""FULL MICROSTATE exhaustive 7bit x3 sites ring (2^21 states).
Compares microscopic reversible temporal density correlation to local
7x7 projected linear-response closure under exactly same stationary
uniform Bernoulli x meter measure. Exact integer autocorrelations
without Monte Carlo or curve fits. Ring width L=3, H=1 so NOT full 2D
hydrodynamics. An independent finite-size countercheck of L=2 results.
"""
import numpy as np,re,json
from fractions import Fraction
from pathlib import Path
p=Path(__file__).resolve().parent
src=(p/'hex_collision_tables.cuh').read_text()
C={z.group(1):np.array([int(t) for t in z.group(2).split(',')],np.int64)
 for z in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',src)}
c0,c1=C['MIXED'],C['REVERSE']
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1),(0,0)],int)
B=np.array([[(s>>j)&1 for j in range(7)] for s in range(128)],int)
L=3;tot=1<<(7*L)
seq=np.arange(tot,dtype=np.uint32)
global_7=((seq[:,None]>>(7*np.arange(L,dtype=np.uint32)))&127).astype(np.uint8)
count=np.array([int(z).bit_count() for z in range(64)],np.int8)
wave=(np.array([2,-1,-1],np.int64))
A0=(count[global_7&63]@wave).astype(np.int16)
variance=int(np.dot(A0.astype(np.int64),A0.astype(np.int64)))
assert variance==tot*9,variance
results={}
for mode in (0,1):
 table=np.empty(128,dtype=np.uint8)
 for s in range(64):
  for m in (0,1):
   mm=m^(s&1) if mode else m
   ss=int((c1 if mm else c0)[s] if mode else c0[s])
   table[s|(m<<6)]=ss|(mm<<6)
 local=table[global_7]
 def trans(cur):
  # independently implement local gate + channels transported around ring
  st=((cur[:,None]>>(7*np.arange(L,dtype=np.uint32)))&127).astype(np.uint8)
  col=table[st]
  nxt=(col&64).copy()
  for j,(dx,dy) in enumerate(vel[:6]):
   nxt|=(np.roll(col,-int(dx),axis=1)&(1<<j))
  out=np.zeros_like(cur)
  for x in range(L):out|=nxt[:,x].astype(np.uint32)<<(7*x)
  return out
 F=trans(seq)
 check=np.bincount(F,minlength=tot)
 assert len(check)==tot and np.all(check==1)
 assert np.all(count[global_7&63].sum(1)==count[((F[:,None]>>(7*np.arange(L,dtype=np.uint32)))&63)].sum(1))
 s=seq.copy()
 corr=[]
 for t in range(31):
  A=(count[(s[:,None]>>(7*np.arange(L,dtype=np.uint32)))&63]@wave).astype(np.int16)
  num=int(np.dot(A.astype(np.int64),A0.astype(np.int64)))
  corr.append(Fraction(num,variance))
  s=F[s]
 # project 7 dim on one-site Bernoulli p=.5 equilibrium
 O=B[table]
 J=(O-.5).T@(B-.5)/128/.25
 kk=2*np.pi/L
 U=np.diag(np.exp(-1j*kk*vel[:,0]))@J
 l=np.array([1,1,1,1,1,1,0],float)
 r=l.copy();c=np.zeros(31)
 for t in range(31):
  c[t]=np.real(l@r)/6
  r=U@r
 first=next((t for t in range(31) if abs(float(corr[t])-c[t])>1e-10),None)
 assert first is not None
 print('LAW',mode,'TOTAL_FULL_WORLDS',tot,'PERMUTATION=PASS','EXACT_VAR',variance)
 print('AUTOCORR_FULL_AND_PROJECTED',[(t,str(corr[t]),round(c[t],9)) for t in range(0,13)])
 print('FIRST_MEMORY_NONMARKOV_STEP',first,'EXACT',corr[first],'PROJECTED',c[first],
       'RESIDUAL',float(corr[first])-c[first])
 results[str(mode)]={'exact_correlation_fraction_first_13':[str(y) for y in corr[:13]],
                     'projected_first_13':c[:13].tolist(),'first_nonclosed_step':first,
                     'first_unclosed_residual':float(corr[first])-c[first]}
out=p/'gtrcm_three_site_exact_dynamical_memory_results.json'
out.write_text(json.dumps({'status':'finite 3site reversible REP/DER/DEM/NEG, no full hex 2D',
                           'total_microstates':tot,'full_measure_stationary_both':True,
                           'world_invertible_both':True,'results':results},indent=2))
print('PASS exact 3site 2^21 microstate reversible stationary correlations and nonclosure proof')
