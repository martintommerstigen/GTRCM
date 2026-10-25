#!/usr/bin/env python3
"""Two nonperiodic changes can be compared without defining a periodic clock.
Only a chosen mathematical representation. Does not derive physical time from P0/D0.
"""
from fractions import Fraction as Q
def dA(s): return 1+2*s
def dB(s): return 2*s+3*s*s
def dSigma(s): return 1+3*s*s
vals=[]
for s in (Q(1,4),Q(1,2),Q(3,4)):
    rel=dB(s)/dA(s)
    assert rel==(dB(s)/dSigma(s))/(dA(s)/dSigma(s))
    assert rel==(-dB(s))/(-dA(s))
    vals.append(rel)
assert vals==[Q(11,24),Q(7,8),Q(51,40)]
def A(v):
    x,y=v
    return (x+1,y)
def B(v):
    x,y=v
    return (x,y+x)
assert B(A((0,0)))==(1,1)
assert A(B((0,0)))==(1,0)
print("PASS: nonperiodic relative changes are reparametrization-invariant")
print("PASS: operative order can be witnessed without cycle counting")
print("NEG: relative derivative by itself does not determine causal orientation or a physical clock")
