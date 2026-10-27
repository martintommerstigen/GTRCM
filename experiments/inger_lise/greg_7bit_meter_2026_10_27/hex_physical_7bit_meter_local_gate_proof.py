#!/usr/bin/env python3
"""Exact local 7-bit reversible meter+field gate preserving 6-bit N,P.
m'=m XOR n0(s); s'=C_m'(s), where C_0=mixed, C_1=its inverse.
The meter controls the actual local collision and is not an oracle.
"""
import re
from pathlib import Path
p=Path(__file__).parent
st=(p/'hex_collision_tables.cuh').read_text()
tables={m.group(1):[int(x) for x in m.group(2).split(',')]
 for m in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',st)}
C0,C1=tables['MIXED'],tables['REVERSE']
assert all(C0[C1[s]]==s and C1[C0[s]]==s for s in range(64))
v=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def q(s):
 return s.bit_count(),sum((s>>i&1)*v[i][0] for i in range(6)),sum((s>>i&1)*v[i][1] for i in range(6))
def T(s,m):
 n=m^(s&1)
 return (C0 if n==0 else C1)[s],n
def Ti(sp,mp):
 s=(C1 if mp==0 else C0)[sp]
 return s,mp^(s&1)
outs=[]
for s in range(64):
 for m in (0,1):
  sn,mn=T(s,m)
  assert Ti(sn,mn)==(s,m)
  assert q(s)==q(sn)
  outs.append((sn,mn))
assert len(set(outs))==128
print('PASS reversible field-meter transition on ALL 128 exact joint local states; N,Px,Py invariant')
print('PASS meter is both affected by actual incoming n0 and controls active collision')
print('WARN meter energy, reset cost, preparation, coherent autonomous clock NOT generated')
