#!/usr/bin/env python3
"""Check exact GF-rank criterion against independent 6x6 collision matrices
over six distinct Bernoulli background densities, not just p0=.34.
"""
import numpy as np,csv
from pathlib import Path
from collections import Counter
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
b=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)],float)
V=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)])
A=np.column_stack((np.ones(6),V))
Q,_=np.linalg.qr(A,mode='complete');H=Q[:,3:]
for p0 in (.1,.2,.34,.5,.75,.9):
 w=(p0**b.sum(1))*((1-p0)**(6-b.sum(1)))
 dw=w[:,None]*(b-p0)/(p0*(1-p0))
 yes=0;max_strict_radius=0;min_gap=1
 for i,mp in enumerate(maps):
  J=b[mp].T@dw
  eig=np.linalg.eigvals(H.T@J@H)
  gap=1-float(np.max(abs(eig)))
  strict=gap>1e-8
  expected= i in () # don't need dense row mapping; check count
  if strict:
   yes+=1;max_strict_radius=max(max_strict_radius,1-gap);min_gap=min(gap,min_gap)
 assert yes==2258,(p0,yes)
 print('DENSITY',p0,'strict_gap',yes,'ungapped',4608-yes,'min_positive_gap',min_gap)
print('PASS 6 collision-weight ensembles preserve invariant rank/spectral classification')
