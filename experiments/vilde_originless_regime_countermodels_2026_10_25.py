#!/usr/bin/env python3
"""Exact audits of beginningless *represented* regimes. Not ontology or physics."""
from itertools import product, combinations
from collections import Counter
from fractions import Fraction
from math import log

def earlier(a,b):
    return a!=b and all(x<=y for x,y in zip(a,b))

for i,j in product(range(-10,11),repeat=2):
    assert earlier((i-1,j),(i,j)) and earlier((i,j-1),(i,j))
for n in range(1,8):
    events=[(i,j) for i in range(-n,n+1) for j in range(-n,n+1)]
    assert len(events)==(2*n+1)**2
    assert earlier((-n-1,-n-1),(-n,-n))

def audit_rectangle(r,c):
    count=Counter()
    for bits in product((0,1),repeat=r+c):
        row,col=bits[:r],bits[r:]
        obs=tuple(row[i]^col[j] for i in range(r) for j in range(c))
        count[obs]+=1
    iid=list(product((0,1),repeat=r*c))
    checks=0
    for sz in range(1,4):
        for inds in combinations(range(r*c),sz):
            a=Counter();b=Counter()
            for x,v in count.items():a[tuple(x[i] for i in inds)]+=Fraction(v,2**(r+c))
            for x in iid:b[tuple(x[i] for i in inds)]+=Fraction(1,2**(r*c))
            assert a==b
            checks+=1
    corners=(0,c-1,c,2*c-1)
    rc_even=sum(Fraction(v,2**(r+c)) for x,v in count.items()
                if sum(x[i] for i in corners)%2==0)
    iid_even=sum(Fraction(1,2**(r*c)) for x in iid
                 if sum(x[i] for i in corners)%2==0)
    assert rc_even==1 and iid_even==Fraction(1,2)
    assert len(count)==2**(r+c-1)
    return checks,r*c,r+c-1,r*c-r-c+1

for r,c in [(2,2),(3,3),(3,4)]:
    checks,observed,rank,cycles=audit_rectangle(r,c)
    print(f"{r}x{c}: {checks} 1-3-subset marginals identical, "
          f"{observed} observable relations, rank {rank}, {cycles} cycle constraints")

p,q=Fraction(4,5),Fraction(1,5)
for fore,back in ((p,q),(Fraction(1,2),Fraction(1,2))):
    K=[[Fraction(0) for j in range(3)] for i in range(3)]
    for i in range(3):
        K[i][(i+1)%3]=fore
        K[i][(i-1)%3]=back
    assert all(sum(K[i])==1 for i in range(3))
    assert all(sum(K[i][j] for i in range(3))==1 for j in range(3))
    print("same stationary distribution 1/3 each; current =", (fore-back)/3)
print("biased entropy production per model step =", float((p-q)*log(float(p/q))))
print("PASS: no fundamental first, even in a chosen REP, does not select dynamics.")
