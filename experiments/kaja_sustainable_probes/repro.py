#!/usr/bin/env python3
"""Sustainable epistemic closure: compact reproducible tests (REP/DER/NEG).
Python stdlib; no emergent time, sensor, energy or physics claimed.
"""
from itertools import product
from math import comb

BEL=(frozenset((0,)),frozenset((1,)),frozenset((0,1)))
ENV=tuple((frozenset(a),frozenset(b)) for a,b in product(((0,),(1,),(0,1)),repeat=2))

def moves(s,cap,p,a,r,F,flip=True,hazard=None):
    B,e=s;out=[]
    if e>=p and (hazard is None or hazard not in B):
        out.append(('probe',tuple((frozenset((x^int(flip),)),e-p) for x in sorted(B))))
    if e>=a and len(B)==1:
        x=next(iter(B));out.append(('serve',((F[x],min(cap,e-a+r)),)))
    return out

def kernel(cap,p,a,r,F,flip=True,hazard=None):
    K={(B,e) for B in BEL for e in range(cap+1)}
    while True:
        N={s for s in K if any(all(child in K for child in children)
             for _,children in moves(s,cap,p,a,r,F,flip,hazard))}
        if N==K:return frozenset(K)
        K=N

def horizon(cap,p,a,r,F,flip=True):
    U={(B,e) for B in BEL for e in range(cap+1)};W=U
    for _ in range(len(U)+2):
        N={s for s in U if any(tag=='serve' and all(child in W for child in C)
             for tag,C in moves(s,cap,p,a,r,F,flip))}
        while True:
            Q={s for s in U if any(tag=='probe' and all(child in N for child in C)
               for tag,C in moves(s,cap,p,a,r,F,flip))}
            if Q<=N:break
            N|=Q
        if N==W:return frozenset(N)
        W=N
    raise AssertionError('finite horizon did not stabilize')

def root(K,cap):return (BEL[2],cap) in K

def run():
    persistent=(BEL[0],BEL[1]);fresh=(BEL[2],BEL[2]);trap=(BEL[2],BEL[1])
    assert root(kernel(2,1,1,1,persistent),2)
    assert not root(kernel(2,1,1,1,fresh),2)
    assert root(kernel(2,1,1,2,fresh),2)
    assert root(kernel(3,1,1,1,trap,True),3)
    assert not root(kernel(2,1,1,1,trap,True),2)
    assert not root(kernel(5,1,1,1,trap,False),5)
    assert root(kernel(2,1,1,1,persistent,False),2)
    assert not root(kernel(2,1,1,1,persistent,True,hazard=0),2)
    checked=0;gain=0;loss=0
    for F in ENV:
        for cap,p,a,r in product(range(1,6),(1,2),(1,2),range(5)):
            A=kernel(cap,p,a,r,F,True)
            assert A==horizon(cap,p,a,r,F,True)
            P=kernel(cap,p,a,r,F,False)
            av=root(A,cap);pv=root(P,cap)
            gain+=av and not pv;loss+=pv and not av;checked+=1
    assert checked==900 and gain==14 and loss==0,(checked,gain,loss)
    resource_checks=0
    for cap,p,a,r in product(range(1,9),(1,2),(1,2),range(7)):
        assert root(kernel(cap,p,a,r,fresh),cap)==(cap>=p+a and r>=p+a)
        assert root(kernel(cap,p,a,r,persistent),cap)==(cap>=p+a and r>=a)
        resource_checks+=1
    assert resource_checks==224
    threshold_checks=0
    for p,a,cap in product((1,2,3),(1,2),range(1,13)):
        assert root(kernel(cap,p,a,a,trap,True),cap)==(cap>=2*p+a)
        assert not root(kernel(cap,p,a,a,trap,False),cap)
        threshold_checks+=1
    assert threshold_checks==72
    eps=.1
    def majority(k):return sum(comb(k,i)*eps**i*(1-eps)**(k-i)
                               for i in range((k+1)//2))
    assert abs(majority(1)-.9)<1e-12
    assert abs(majority(3)-.972)<1e-12
    assert abs(majority(5)-.99144)<1e-12
    print('PASS: 900 bounded-horizon/game-kernel comparisons, 224 resource predictions, 72 active steering thresholds')
    print('Active vs passive: gain',gain,'loss',loss,'(for this 900-case parameter family)')
    print('Noisy survival at horizon 100 (single,3-vote,5-vote):',*[majority(k)**100 for k in (1,3,5)])

if __name__=='__main__':run()
