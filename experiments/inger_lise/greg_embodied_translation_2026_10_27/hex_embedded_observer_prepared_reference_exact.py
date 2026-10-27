#!/usr/bin/env python3
"""Independent embedded meter critique inspired by Selje/Truls, tied to
Inger Lise's own 7-bit gate. Observation is LOCAL causal contact and
accessible CURRENT physical traces, not a free external state read.

6-bit kinetic field s; observer meter m; second witness/record bit r.
All three are in the same reversible physical transition:
r_new = r XOR m
m_new = m XOR n0(s)
s_new = C_{m_new}(s)
For prepared r=0 the two CURRENT accessible bits (m_new,r_new)
carry n0(s)=m_new XOR r_new, even when m was an unknown uniformly
mixed bit and m_new alone has no information about n0(s).
Preparation cost of r=0, apparatus construction, and real-time clock
are NOT generated. This is a finite conditional proof, not consciousness.
"""
import re,math
from pathlib import Path
import numpy as np
from fractions import Fraction
p=Path(__file__).resolve().parent
z=(p/'hex_collision_tables.cuh').read_text()
maps={x.group(1):[int(v) for v in x.group(2).split(',')]
      for x in re.finditer(r'COLL_(\w+)\[64\] = \{([^}]+)',z)}
C0=maps['MIXED'];C1=maps['REVERSE']
assert all(C0[C1[s]]==s and C1[C0[s]]==s for s in range(64))
def go(s,m,r):
  rr=r^m
  mm=m^(s&1)
  ss=C0[s] if mm==0 else C1[s]
  return ss,mm,rr
def back(ss,mm,rr):
  s=C1[ss] if mm==0 else C0[ss]
  m=mm^(s&1)
  r=rr^m
  return s,m,r
vel=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def NPxPy(s):
 return s.bit_count(),sum(((s>>i)&1)*v[0] for i,v in enumerate(vel)),sum(((s>>i)&1)*v[1] for i,v in enumerate(vel))
for s in range(64):
  for m in (0,1):
    for r in (0,1):
      out=go(s,m,r)
      assert back(*out)==(s,m,r)
      assert NPxPy(s)==NPxPy(out[0])
      if r==0:assert out[1]^out[2]==(s&1)
print('PASS exact 256/256 joint field+two-meter-bit states bijective; N,Px,Py conserved for all')
print('PASS with record reference r=0, current observer pair reveals input n0 with no inverse-oracle')
def h(p):
 return 0. if p<=0 or p>=1 else -p*math.log2(p)-(1-p)*math.log2(1-p)
physical_p=.34
# Full 64-input exact Bernoulli products, meter uniform independent, record blank:
for eps in (0.,.01,.05,.1,.2,.5):
  # actual prepared bit r has noise P(r=1)=eps; random m uniform.
  dist=np.zeros((2,2,2),float) # x, meter_new, ref_new
  for s in range(64):
    n=s.bit_count()
    prob=(physical_p**n)*((1-physical_p)**(6-n))
    x=s&1
    for m in (0,1):
      for r in (0,1):
        rrprob=(1-eps) if r==0 else eps
        so,mo,ro=go(s,m,r)
        dist[x,mo,ro]+=prob*.5*rrprob
  assert abs(dist.sum()-1)<1e-11
  xdist=dist.sum((1,2))
  mdist=dist.sum((0,2))
  rdist=dist.sum((0,1))
  def entropy(a):
    a=a[a>0]
    return -float(np.sum(a*np.log2(a)))
  joint=entropy(dist)
  mutual_x_pair=entropy(xdist)+entropy(dist.sum(axis=0))-joint
  mutual_x_monobit=entropy(xdist)+entropy(mdist)-entropy(dist.sum(axis=2))
  # the pair outcome XOR m' XOR r' is n0 XOR r, BSC with prep noise eps
  predicted=h(eps+(1-2*eps)*physical_p)-h(eps)
  assert abs(mutual_x_pair-predicted)<1e-11
  assert abs(mutual_x_monobit)<1e-11
  print(f'PREP_NOISE eps={eps:.2f}: I(n0;m_new)={mutual_x_monobit:.9f} bit; I(n0;(m_new,r_new))={mutual_x_pair:.9f} bit; bound={predicted:.9f}')
print('RESULT: mere coupling does not guarantee lasting accessible traces, second prepared physical bit can rescue local causal observation')
