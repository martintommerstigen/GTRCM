#!/usr/bin/env python3
"""Exact integer finite-field rank test, ALL 4608 collision maps.
Sufficiency independent of Bernoulli p0 for *linear additive invariant*
dimension. Compare independent spectral-gapped count.
"""
import csv,numpy as np
from collections import Counter
from pathlib import Path
p=Path(__file__).parent
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
bits=np.array([[(s>>i)&1 for i in range(6)] for s in range(64)],dtype=np.int32)
def rank_mod(M,prime):
 A=(M.copy()%prime).astype(np.int32)
 r=0
 for col in range(A.shape[1]):
  pivot=None
  for j in range(r,A.shape[0]):
   if A[j,col]%prime!=0:pivot=j;break
  if pivot is None:continue
  A[[r,pivot]]=A[[pivot,r]]
  inv=pow(int(A[r,col]),-1,prime)
  A[r]=(A[r]*inv)%prime
  for j in range(r+1,A.shape[0]):
   if A[j,col]%prime:
    A[j]=(A[j]-A[j,col]*A[r])%prime
  r+=1
  if r==A.shape[1]:break
 return r
classes=Counter()
spectral=list(csv.DictReader((p/'hex_all_4608_molecular_chaos_spectral_gaps.csv').open()))
for i,mp in enumerate(maps):
 Delta=bits[mp]-bits
 # only ~20 nonzero rows; accelerate
 Delta=Delta[np.any(Delta!=0,axis=1)]
 ranks=[rank_mod(Delta,q) for q in (5,7,11)]
 assert ranks[0]==ranks[1]==ranks[2],(i,ranks)
 r=ranks[0]
 classes[r]+=1
 inferred_gap=float(spectral[i]['linear_gap'])>1e-8
 assert (r==3)==inferred_gap,(i,r,inferred_gap)
print('EXACT_COLLISION_CHANGE_MATRIX_RANK_CLASSES',dict(sorted(classes.items())))
print('DIM_OF_LINEAR_ADDITIVE_INVARIANTS',dict(sorted((6-r,n) for r,n in classes.items())))
print('PASS GF(5),GF(7),GF(11) rank agreement and 4608/4608 spectral gap classification')
