#!/usr/bin/env python3
"""INDEPENDENT CPU exhaustive audit, four local token tours, physical archives.
Tests every one of 65536 initial states and all 256 rules.
"""
from pathlib import Path
import csv
import numpy as np
from numba import njit

@njit
def count_signature(a_orig,b_orig):
 signatures=np.empty(256,np.uint32)
 for rule in range(256):
  older=a_orig; current=b_orig; meter=0
  archive1=0;archive2=0;archive3=0
  for lap in range(4):
   for site in range(8):
    left=(current>>((site+7)%8))&1
    mid=(current>>site)&1
    right=(current>>((site+1)%8))&1
    selector=4*left+2*mid+right
    output=((older>>site)&1)^((rule>>selector)&1)^((meter>>site)&1)
    mask=1<<site
    next_meter=((meter>>site)&1)^output
    older=(older&~mask)|(mid<<site)
    current=(current&~mask)|(output<<site)
    meter=(meter&~mask)|(next_meter<<site)
    if lap==0:archive1|=next_meter<<site
    if lap==1:archive2|=next_meter<<site
    if lap==2:archive3|=next_meter<<site
  signatures[rule]=np.uint32(archive1 | (archive2<<8) | (archive3<<16) | (meter<<24))
 ss=np.sort(signatures)
 count=1
 for k in range(1,256):
  if ss[k]!=ss[k-1]:count+=1
 return count
@njit
def all_preps():
 out=np.empty(65536,np.int16)
 for v in range(65536):
  out[v]=count_signature(v//256,v%256)
 return out
from time import perf_counter
t0=perf_counter();found=all_preps();elapsed=perf_counter()-t0
expected=np.array([int(x['unique_4']) for x in csv.DictReader(
 (Path(__file__).parent/'async_authoritative_unique_counts.csv').open())],dtype=np.int16)
assert np.array_equal(found,expected),[(i,int(x),int(y)) for i,(x,y) in enumerate(zip(found,expected)) if x!=y][:5]
winning=[(int(i//256),int(i%256)) for i in np.flatnonzero(found==256)]
assert winning==[(53,143),(86,147)],winning
print('PASS independent CPU EXACTLY matches 65536 GPU prep counts')
print('PASS winning physical initial preparations',winning)
print('PASS max distinguishable 256, only 2 of 65536')
print('MIN',int(found.min()),'MEAN',float(found.mean()),'CPU_seconds',elapsed)
# Check inverse with three archived memories and token cycle phase for random events.
def one_event(a,b,m,q1,q2,q3,j,phase,r):
 oldm=(m>>j)&1;oldb=(b>>j)&1
 p=(((b>>((j-1)%8))&1)<<2)|(oldb<<1)|((b>>((j+1)%8))&1)
 nextb=((a>>j)&1)^((r>>p)&1)^oldm
 newm=oldm^nextb;bit=1<<j
 a=(a&~bit)|(oldb<<j); b=(b&~bit)|(nextb<<j);m=(m&~bit)|(newm<<j)
 if phase==0:q1^=newm<<j
 if phase==1:q2^=newm<<j
 if phase==2:q3^=newm<<j
 nextphase=(phase+int(j==7))%4
 return a,b,m,q1,q2,q3,(j+1)%8,nextphase
def undo(a,b,m,q1,q2,q3,jafter,phaseafter,r):
 j=(jafter-1)%8;phase=(phaseafter-int(j==7))%4
 bit=1<<j;nowm=(m>>j)&1
 if phase==0:q1^=nowm<<j
 if phase==1:q2^=nowm<<j
 if phase==2:q3^=nowm<<j
 oldb=(a>>j)&1;oldm=nowm^((b>>j)&1)
 p=(((b>>((j-1)%8))&1)<<2)|(oldb<<1)|((b>>((j+1)%8))&1)
 olda=((b>>j)&1)^((r>>p)&1)^oldm
 a=(a&~bit)|(olda<<j);b=(b&~bit)|(oldb<<j);m=(m&~bit)|(oldm<<j)
 return a,b,m,q1,q2,q3,j,phase
rg=np.random.default_rng(777)
for rule in range(256):
 for test in range(200):
  s=tuple(int(v) for v in rg.integers(0,256,size=6)) + (int(rg.integers(0,8)),int(rg.integers(0,4)))
  assert undo(*one_event(*s,rule),rule)==s
print('PASS physical four-layer memory/tour-token exact inverse, 51200 random events')
