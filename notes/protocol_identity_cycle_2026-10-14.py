#!/usr/bin/env python3
"""Vera, 2026-10-14: protocol-relative individuation and three-clock loop.
Finite REP/DER/DEM, not an ontological GEN theorem. Python stdlib only.
"""
from itertools import product
from math import sqrt
X=list(product((0,1),repeat=2))
A=lambda s:s[0]
B=lambda s:s[0]^s[1]
def partition(probes):
    d={}
    for x in X:d.setdefault(tuple(p(x) for p in probes),[]).append(x)
    return tuple(tuple(z) for z in d.values())
for label, ps, n in [('none',[],1),('A',[A],2),('B',[B],2),('A+B',[A,B],4)]:
    p=partition(ps);assert len(p)==n
    print(label,p)
for s in (0,1):
    original=(s,0);after=(original[1],original[0])
    assert after==(0,s)
    assert (after[1],after[0])==original
print('SWAP transfers the locally distinguishable bit to external record.')
rAB=1/2; rBC=2/4
rCA=4/sqrt(1-.6**2)
H=rAB*rBC*rCA
assert abs(H-1.25)<1e-12
assert abs(rAB*rBC*(4/1)-1)<1e-12
print(f'AB={rAB:.4f}, BC={rBC:.4f}, CA={rCA:.4f}, H={H:.4f}')
print('Without contextual change H=1.0000')
