#!/usr/bin/env python3
"""GTRCM CONDITIONAL DEM: physically mediated instrument -> prepared
comparator -> bodily (here: 'megsk') register, all inside one 10-bit
reversible physics with local N/P-preserving field backreaction.

x = 6-bit physical channel state, m = raw sensor, r = physical reference,
z = physical comparator, w = integrated body/record. No free world-oracle.
Forward interaction:
r1 = r xor m
m1 = m xor bit0(s)
z1 = z xor m1 xor r1
w1 = w xor z1
s1 = C[w1](s), where C0=mixed and C1=its inverse.

Note that field microstate changes with final embodied register w1,
not a separate external measurement command. Physically accessible
w1 only distinguishes original input channel if r,z,w are prepared or
their joint noise structure is already available. m may be maximally
unknown; the reference r cancels its unobserved bit via physical gates.

Every 10-bit map is bijective. Not a source law from GTRCM; we assume
channels, truth tables, a prep mechanism, a schedule and constant N,P.
"""
from pathlib import Path
from itertools import product
import re,math
import numpy as np
p=Path(__file__).resolve().parent
src=(p/"hex_collision_tables.cuh").read_text()
tabs={m.group(1):tuple(int(q) for q in m.group(2).split(","))
 for m in re.finditer(r"COLL_(\w+)\[64\] = \{([^}]+)",src)}
C0=tabs["MIXED"];C1=tabs["REVERSE"]
assert all(C0[C1[s]]==C1[C0[s]]==s for s in range(64))
vel=((1,0),(0,1),(-1,1),(-1,0),(0,-1),(1,-1))
def conserved(s):
 return (s.bit_count(),
         sum(((s>>i)&1)*v[0] for i,v in enumerate(vel)),
         sum(((s>>i)&1)*v[1] for i,v in enumerate(vel)))
def forward(s,m,r,z,w):
    r1=r^m
    m1=m^(s&1)
    z1=z^m1^r1
    w1=w^z1
    s1=(C1 if w1 else C0)[s]
    return s1,m1,r1,z1,w1
def inverse(s1,m1,r1,z1,w1):
    s=(C0 if w1 else C1)[s1]
    w=w1^z1
    z=z1^m1^r1
    m=m1^(s&1)
    r=r1^m
    return s,m,r,z,w
images=set()
for state in product(range(64),(0,1),(0,1),(0,1),(0,1)):
    o=forward(*state)
    assert inverse(*o)==state
    assert conserved(state[0])==conserved(o[0])
    if state[2:]==(0,0,0):
        assert o[4]==(state[0]&1)
    images.add(o)
assert len(images)==1024
print("PASS 1024 distinct 10-bit physical-world physical-instrument body-map states, exact bijection; conserved N,P")
print("PASS r=z=w=0 physically prepared: embodied register w1 reads encountered bit0(s), independent of unknown m")
H=lambda q:(-q*math.log2(q)-(1-q)*math.log2(1-q)) if 0<q<1 else 0.
p_source=.34
for error_r,error_z,error_w in ((0,0,0),(.01,.01,.01),(.05,.05,.05),(.10,.10,.10),(.20,.20,.20),(.50,0,0)):
    er=(1-(1-2*error_r)*(1-2*error_z)*(1-2*error_w))/2
    observed=er+(1-2*er)*p_source
    info=H(observed)-H(er)
    print(f'PREP_NOISE r,z,w=({error_r:.2f},{error_z:.2f},{error_w:.2f}): current_embodied_mutual_information={info:.9f} bit; effective_bit_error={er:.5f}')
print("CRITICAL: w1 is physical outcome. S'_1 depends on w1; recorded distinction itself alters the field future. Entire system invertible.")
print("OPEN: no source of r/z/w blank prep; no body viability, learning, local time emergence, energy of sensor, quantum/Born or GR.")
