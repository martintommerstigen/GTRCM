#!/usr/bin/env python3
"""Embedded reversible physical comparator: field 6 bits + meter m +
reference r + readout z. Every bit is a physical modeled register;
no analyst XOR required to obtain actual locally accessible output z'.

r'=r XOR m
m'=m XOR input_channel_0(s)
z'=z XOR m' XOR r'
s'=C[m'](s)
All transitions invertible for the full 2^9=512 state system.
For prepared r=z=0, output readout z'=input_channel_0(s).
If r/z not prepared, information is attenuated by their joint errors.
No physical cost of initialization/clock/generated gate has been derived.
"""
import math,re
from pathlib import Path
import numpy as np
p=Path(__file__).resolve().parent
txt=(p/'hex_collision_tables.cuh').read_text()
M={x.group(1):tuple(map(int,x.group(2).split(','))) for x in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',txt)}
C0,C1=M['MIXED'],M['REVERSE']
vel=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def conserved(s):
 return (s.bit_count(),sum((s>>i&1)*v[0] for i,v in enumerate(vel)),sum((s>>i&1)*v[1] for i,v in enumerate(vel)))
def go(s,m,r,z):
 rr=r^m
 mm=m^(s&1)
 zz=z^mm^rr
 ss=(C1 if mm else C0)[s]
 return ss,mm,rr,zz
def back(ss,mm,rr,zz):
 s=(C0 if mm else C1)[ss]
 m=mm^(s&1)
 r=rr^m
 z=zz^mm^rr
 return s,m,r,z
out=[]
for s in range(64):
 for m in range(2):
  for r in range(2):
   for z in range(2):
    n=go(s,m,r,z)
    assert back(*n)==(s,m,r,z)
    assert conserved(s)==conserved(n[0])
    if r==z==0:assert n[3]==(s&1)
    out.append(n)
assert len(set(out))==512
print('PASS 512/512 local joint-field-meter-reference-comparator states reversible and N/P-preserving')
print('PASS with physically prepared r=z=0, actual output z_new equals physically encountered input n0(s), even for UNKNOWN m')
def h(q):
 return -q*math.log2(q)-(1-q)*math.log2(1-q) if 0<q<1 else 0.
density=.34
for eps_r,eps_z in ((0,0),(.01,0),(.05,.05),(.1,.1),(.2,.2),(.5,.0)):
 # XOR of independent wrong-initialization bits
 eps=eps_r+eps_z-2*eps_r*eps_z
 info=h(eps+(1-2*eps)*density)-h(eps)
 print(f'reference_noise={eps_r:.2f} readout_noise={eps_z:.2f} mutual_information_at_fixed_input_p034_bit={info:.9f} effective_noise={eps:.5f}')
print('OPEN: who constructs and resets r,z; how stores many successive observed distinctions; how compares physical clocks; NO free external full-state oracle')
