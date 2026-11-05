#!/usr/bin/env python3
"""Egil R74: infinite level-index countermodel; NO physical level is claimed.
Origin: Martin GTRCM 2026-11-05 -> Eik R103/R104 -> Kime R63 -> R74.
Bits are represented responses, not matter or universes. Chosen rule:
x'[j] = x[j] xor x[j-1] xor (c[j] & h[j] & x[j-2]);
h'[j] = h[j] xor (x[j] & x[j-1]); c[j]=1 if j divisible by 3.
j ranges over all integers with no top or bottom. Synchronous 'time' is REP.
"""
from itertools import product

def c(j,override=None):
    return (override[j] if override is not None and j in override
            else int(j%3==0))

def step(state,override=None):
    x,h=state
    indices=set(x)|set(h)|{j+1 for j in x}|{j+2 for j in x}
    a,b={},{}
    for j in indices:
        xj,x1,x2=x.get(j,0),x.get(j-1,0),x.get(j-2,0)
        hj=h.get(j,0)
        v=xj^x1^(c(j,override)&hj&x2)
        w=hj^(xj&x1)
        if v:a[j]=v
        if w:b[j]=w
    return a,b

def observe(state,left=-2,right=2):
    x,h=state
    return tuple((x.get(j,0),h.get(j,0)) for j in range(left,right+1))

def detect(start,modified,horizon):
    a=b=start
    for t in range(horizon+1):
        if observe(a)!=observe(b):
            return t
        a=step(a)
        b=step(b,modified)
    return None

def main():
    # Local effective response is different at different level labels.
    for j in range(-10,11):
        x,h=step(({j-2:1},{j:1}))
        assert x.get(j,0)==c(j)
    assert c(3)==1 and c(4)==0
    # Current history changes an effective law even with identical x.
    a=step(({1:1},{})); b=step(({1:1},{3:1}))
    assert a[0].get(3,0)==0 and b[0].get(3,0)==1
    # A real local contact can create the present trace.
    assert step(({2:1,3:1},{}))[1].get(3,0)==1
    # Finite propagation: changing law arbitrarily far outside a finite
    # observer's causal cone cannot change the early record.
    for T in range(1,10):
        k=-2*T-14
        while k%3==0:k-=1
        initial=({k-2:1},{k:1})
        a=b=initial
        for t in range(T+1):
            assert observe(a)==observe(b),(T,k,t)
            a=step(a);b=step(b,{k:1})
        first=detect(initial,{k:1},10*T+90)
        assert first is not None and first>T,(T,k,first)
        print(f"T={T} differing lower-layer law at j={k}, "
              f"first observable difference at t={first}")
    # An apparent zero value is a value of a chosen probe,
    # NOT metaphysical nothingness.
    print("PASS: levels are unbounded in both index directions, "
          "and have nonidentical effective couplings.")
    print("PASS: actual consequences can modify local future response rules.")
    print("PASS: all 9 finite-horizon tests are law-blind then later resolve.")
    print("NEG: finite observed transcript cannot imply a terminal level.")
    print("OPEN: physical cross-scale reality is not demonstrated.")
    print("ALL R74 CHECKS PASS")

if __name__=="__main__":
    main()
