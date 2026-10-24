#!/usr/bin/env python3
"""Vilde Rolf: exact focusing and topology/information no-go for copy-birth."""
from itertools import product
from math import gamma,pi,sqrt

def focused_expectation(t):
    m,D,c=3,4.,1.
    for _ in range(t):
        c+=1/m
        D*=1+1/m
        m+=2
    return (4+2*c-D)/(2*m)

for t in (0,1,2,3,4,10,20,100):
    P=1.
    for s in range(t):P*=1+1/(3+2*s)
    if t<100:assert abs(P-sqrt(pi)/2*gamma(t+2)/gamma(t+1.5))<1e-9
assert focused_expectation(3)>0>focused_expectation(4)

initial={(0,1),(1,2),(0,2)}
after_birth=initial|{(0,3),(1,3)}
assert len(after_birth)==5
assert len(after_birth|{(2,3)})==6

for n in (3,4,5):
    irreversible={};reversible={}
    for x in product((0,1),repeat=n):
        y=list(x);y[0]=x[1];y.append(x[1])
        z=list(x);z[0]=x[1];z.append(x[0])
        irreversible.setdefault(tuple(y),[]).append(x)
        reversible.setdefault(tuple(z),[]).append(x)
    assert len(irreversible)==2**(n-1)
    assert all(len(pre)==2 for pre in irreversible.values())
    assert len(reversible)==2**n

for t in (0,1,2,3,4,5,10,20,100):
    print(t,f"{focused_expectation(t):+.9f}")
print("PASS: 2-tree, explicit extra wedge K4, noninjective copying, reversible lift.")
print("MODEL ONLY: no Lorentz geometry, horizon thermodynamics or physical gravity.")
