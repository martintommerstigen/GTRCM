#!/usr/bin/env python3
"""Independent exhaustive CPU check of CUDA 8-cell one-tour identifiability.
All 65536 initial a,b, 256 rules, active physical meter m initially zero.
"""
import csv
import numpy as np
from numba import njit,prange,set_num_threads
from pathlib import Path
set_num_threads(8)
@njit
def out(rule,a,b):
 m=0
 for j in range(8):
  mask=1<<j
  left=(b>>((j+7)%8))&1
  mid=(b>>j)&1
  right=(b>>((j+1)%8))&1
  p=(left<<2)|(mid<<1)|right
  u=((a>>j)&1)^((rule>>p)&1)^((m>>j)&1)
  a=(a&~mask)|(mid<<j)
  b=(b&~mask)|(u<<j)
  m=(m&~mask)|((((m>>j)&1)^u)<<j)
 return m
@njit
def exhaustive():
 unique=np.zeros(65536,np.int16)
 for prep in range(65536):
  seen=np.zeros(256,np.uint8)
  a=prep>>8;b=prep&255
  for rule in range(256):
   seen[out(rule,a,b)]=1
  unique[prep]=np.sum(seen)
 return unique
got=exhaustive()
p=Path(__file__).parent/"async_authoritative_unique_counts.csv"
expected=np.array([int(r["unique_1"]) for r in csv.DictReader(p.open())],dtype=np.int16)
assert np.array_equal(got,expected)
assert got.max()==90
assert np.sum(got==90)==64
assert int(got[7*256+102])==90
assert got.min()==5
print("PASS exhaustive independent CPU equals CUDA for ALL 65536 preparations")
print("MAX DISTINCT",int(got.max()),"MAX PREPS",int(np.sum(got==90)),"MIN",int(got.min()))
print("COUNT OF PREPS IDENTIFYING ALL 256",int(np.sum(got==256)))
print("AVERAGE DISTINCT",float(np.mean(got)))
