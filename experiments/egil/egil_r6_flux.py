#!/usr/bin/env python3
from math import comb
for d in range(1,6):
    for r in range(1,9):
        n=sum(2**k*comb(d,k)*comb(r-1,k-1) for k in range(1,min(d,r)+1))
        assert n>0
        if d==3: assert n==4*r*r+2
print('PASS: 40 shell controls')
