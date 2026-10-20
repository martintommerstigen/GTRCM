#!/usr/bin/env python3
"""Finite resource supply test in a toy active-measurement model."""
from fractions import Fraction as Q
p=Q(3,5); q=1-p
def viability(n):
    d={6:Q(1)}
    for _ in range(n):
        t={}
        for e,w in d.items():
            for g,prob in ((0,q),(6,p)):
                z=min(6,e-2+g)
                if z>=2:t[z]=t.get(z,Q(0))+w*prob
        d=t
    return sum(d.values(),Q(0))
assert p*6>2
assert (1-q**3)/(p*q**3)==Q(195,8)
assert abs(float(viability(100))-0.01201806299497866)<1e-12
assert float(viability(300))<1e-5
print('PASS: positive average supply and finite-horizon persistence are distinct')
