#!/usr/bin/env python3
"""Independent vectorized NumPy reference for selected 4608-rule GPU sweep.
Input is the exact randomized initial field emitted by source C++ MT19937_64.
No CUDA collision or streaming kernels used. Checks 14 heldout timepoints.
"""
import csv
import numpy as np
from pathlib import Path
p=Path(__file__).parent; W=H=256
a=np.frombuffer((p/'hex_all_4608_initial_state.u8').read_bytes(),np.uint8).reshape(H,W)
assert a.shape==(H,W)
maps=np.frombuffer((p/'hex_all_4608_collision_tables.u8').read_bytes(),np.uint8).reshape(4608,64)
rows=list(csv.DictReader((p/'hex_gpu_reference_0_128.csv').open()))
records={(int(q['rule']),int(q['step'])):q for q in rows}
times=sorted({int(q['step']) for q in rows})
cos=np.cos(2*np.pi*2*np.arange(W)/W)
pop=np.array([int(q).bit_count() for q in range(64)])
vel=np.array([(1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1)])
def metrics(arr):
 N=pop[arr]
 mass=int(N.sum())
 px=sum(int(np.count_nonzero(arr & (1<<i))) *int(vel[i,0]) for i in range(6))
 py=sum(int(np.count_nonzero(arr & (1<<i))) *int(vel[i,1]) for i in range(6))
 c=float(np.sum(N*cos[None,:]))
 return (mass,px,py,c)
def step(arr,rule):
 c=maps[rule][arr]
 out=np.zeros_like(c)
 for bit,(dx,dy) in enumerate(vel):
  shifted=np.roll(c,(int(dy),int(dx)),axis=(0,1))
  out |= shifted & (1<<bit)
 return out
for rule in (0,53,61,90,127):
 b=a.copy()
 diffs=[]
 for t in range(501):
  if t in times:
   N,px,py,c=metrics(b)
   r=records[(rule,t)]
   assert N==int(float(r['mass']))
   assert px==int(float(r['px']))
   assert py==int(float(r['py']))
   err=abs(c-float(r['cos_mode']))
   diffs.append(err)
   assert err<.003,(rule,t,c,r['cos_mode'],err)
  if t<500:b=step(b,rule)
 print('PASS independent NumPy reproduced all 14 GPU Fourier/conservation samples rule',rule,'max_absolute_cos_error',max(diffs))
print('PASS independent 5-rule GPU microphysics audit all 70 sample points')
