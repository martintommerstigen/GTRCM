#!/usr/bin/env python3
"""Independent selected CPU audit of the local-token CUDA experiment.
Numba accelerated; exactly the same seeded initial states, different code.
"""
from pathlib import Path
import csv
import numpy as np
from numba import njit

@njit
def rnd(v):
 v=(v^(v<<13))&0xffffffff
 v=(v^(v>>17))&0xffffffff
 v=(v^(v<<5))&0xffffffff
 return v

@njit
def g(a,b,m,rule,j,L,active):
 bit=1<<j
 l=(b>>((j+L-1)%L))&1
 mid=(b>>j)&1
 right=(b>>((j+1)%L))&1
 p=4*l+2*mid+right
 cv=((a>>j)&1)^((rule>>p)&1)
 if active: cv^=(m>>j)&1
 nv=((m>>j)&1)^cv
 a=(a&~bit)|(mid<<j)
 b=(b&~bit)|(cv<<j)
 if active:m=(m&~bit)|(nv<<j)
 return a,b,m

@njit
def pop(v):
 ct=0
 while v:
  v&=v-1;ct+=1
 return ct

@njit
def aggregate(rule,L):
 sums=np.zeros(12,np.int64)
 mask=(1<<L)-1
 for sample in range(4096):
  seed=rnd((0x9e3779b9^(rule*2654435761)^(sample*2246822519+17))&0xffffffff)
  a=seed&mask
  seed=rnd(seed);b=seed&mask
  seed=rnd(seed);j0=seed%L
  ap=a;bp=b;mp=0
  am=a;bm=b;mm=0
  az=a;bz=b;mz=0
  jp=j0;jm=j0;jz=j0
  retp=0;retm=0
  for lap in range(1,25):
   for t in range(L):
    ap,bp,mp=g(ap,bp,mp,rule,jp,L,True)
    am,bm,mm=g(am,bm,mm,rule,jm,L,True)
    az,bz,mz=g(az,bz,mz,rule,jz,L,False)
    jp=(jp+1)%L;jm=(jm+L-1)%L;jz=(jz+1)%L
   direct=pop(ap^am)+pop(bp^bm)+pop(mp^mm)
   if direct!=0:sums[11]+=1
   if lap==1:
    sums[0]+=direct
    sums[1]+=int(direct!=0)
    sums[2]+=pop(ap^am)+pop(bp^bm)
    sums[3]+=pop(ap^az)+pop(bp^bz)
   if retp==0 and ap==a and bp==b and mp==0:retp=lap
   if retm==0 and am==a and bm==b and mm==0:retm=lap
  finaldir=pop(ap^am)+pop(bp^bm)+pop(mp^mm)
  finact=pop(ap^az)+pop(bp^bz)
  sums[4]+=finaldir
  sums[5]+=int(finaldir!=0)
  sums[6]+=finact
  sums[7]+=int(finact!=0)
  sums[8]+=pop(mp)
  sums[9]+=int(retp!=0)
  sums[10]+=int(retm!=0)
 return sums.astype(np.float64)/4096

d=Path(__file__).parent
rules=(0,1,15,30,51,90,110,150,204,240,255)
cols=("first_dir_hamming","first_dir_fraction","first_dir_ab_hamming",
      "first_meter_backreaction","final_dir_hamming","final_dir_fraction",
      "final_meter_backreaction","final_meter_fraction","final_meter_ones",
      "return_cw_within_horizon","return_ccw_within_horizon","disagree_sweeps")
for L in (12,20,28):
 rows=list(csv.DictReader((d/f'async_token_meter_L{L}.csv').read_text().splitlines()[1:]))
 for rule in rules:
  cpu=aggregate(rule,L)
  gpu=np.array([float(rows[rule][key]) for key in cols])
  err=np.max(np.abs(cpu-gpu))
  assert err<1e-8,(L,rule,err,cpu,gpu)
  print("PASS L",L,"rule",rule,"CPU_GPU_max_error",err,
        "first_order_fraction",cpu[1],"final_meter_backreaction",cpu[6])
print("PASS independent CPU matches all 12 GPU metrics for 33 rule/L cases")
