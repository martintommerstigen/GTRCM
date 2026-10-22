#!/usr/bin/env python3
"""Finite calculations for GTRCM operational witnesses; standard library."""
from collections import Counter
from itertools import combinations, product
from fractions import Fraction
from math import comb, log2, exp

def observed(m, kind, channels):
    out=Counter()
    for bits in product((0,1),repeat=m-1):
        last=kind
        for b in bits: last ^= b
        ys=bits+(last,)
        out[tuple(ys[j] for j in channels)]+=1
    return out

def audit():
    cases=0
    for m in range(2,9):
        for n in range(m):
            for subset in combinations(range(m),n):
                assert observed(m,0,subset)==observed(m,1,subset)
                cases+=1
        assert not(set(observed(m,0,range(m))) & set(observed(m,1,range(m))))
    assert cases==501
    epsilon=Fraction(1,10)
    for m,needed in ((2,11),(4,29),(8,191)):
        q=(1-(1-2*epsilon)**m)/2
        h=lambda t:-t*log2(t)-(1-t)*log2(1-t)
        error=lambda n:sum(comb(n,k)*float(q)**k*(1-float(q))**(n-k)
                           for k in range((n+1)//2,n+1))
        assert error(needed)<.01 and error(needed-2)>=.01
        print(m,'noise',float(q),'information',1-h(float(q)),
              'repeats',needed,'error',error(needed))
    # Testing only what is available to each pair fails transitivity.
    access={'a':{'p','r'},'b':{'p','q'},'c':{'q','r'}}
    outputs={('a','p'):0,('b','p'):0,('b','q'):0,('c','q'):0,
             ('a','r'):0,('c','r'):1}
    same=lambda x,y:all(outputs[x,t]==outputs[y,t]
                        for t in access[x]&access[y])
    assert same('a','b') and same('b','c') and not same('a','c')
    for a,b,g in product((0,1),repeat=3):
        assert (a^g)^(b^g)==a^b
    z=lambda t:1-(1+t)*exp(-t)
    low,high=1.,2.
    for _ in range(80):
        mid=(low+high)/2
        if z(mid)<.5:low=mid
        else:high=mid
    assert abs(z((low+high)/2)-.5)<1e-12
    print('complete proper subsets:',cases,
          'dynamic witness threshold:',(low+high)/2)
    print('All checks passed; these are conditional model tests.')

if __name__=='__main__':
    audit()
