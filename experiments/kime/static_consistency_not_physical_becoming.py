#!/usr/bin/env python3
"""Kime R21: static global consistency cannot select actual physical becoming.

EXACT count of all endofunctions on four anonymous represented states.
All dynamical endofunctions have cycles but may have 0, 1, or many fixed
points. Any attempt to equate JA with one static fixed point is falsified.
This is a chosen finite REP, not a proof about actual quantum dynamics.
"""
from collections import Counter
from itertools import product
from math import comb

STATES=range(4)

def main():
    hist=Counter()
    witness={}
    total=0
    for mapping in product(STATES,repeat=4):
        fixed=sum(mapping[s]==s for s in STATES)
        hist[fixed]+=1
        witness.setdefault(fixed,mapping)
        total+=1
        # Every finite deterministic function has a cycle (not necessarily
        # a stationary point) after at most n+1 visited states.
        for start in STATES:
            seen=set()
            pos=start
            while pos not in seen:
                seen.add(pos)
                pos=mapping[pos]
            assert len(seen)<=len(STATES)
    assert total==256
    assert hist==Counter({0:81,1:108,2:54,3:12,4:1}),hist
    for k in STATES:
        assert hist[k]==comb(4,k)*3**(4-k)

    nofixed=witness[0]
    multifixed=witness[2]
    assert all(nofixed[s]!=s for s in STATES)
    assert sum(multifixed[s]==s for s in STATES)==2

    # Two models with same accessibility Gamma={0,1} at each preparation
    # but different physical event frequencies:
    # World U: next event chosen 1/2,1/2.
    # World W: next event chosen 1/4,3/4.
    # Self-consistency and support do not choose a unique probability.
    pU=(.5,.5)
    pW=(.25,.75)
    assert all(p>0 for p in pU+pW)
    assert abs(sum(pU)-1)<1e-15 and abs(sum(pW)-1)<1e-15
    assert pU!=pW
    print('exact endofunctions:',total)
    print('fixed-point histogram',dict(sorted(hist.items())))
    print('no-fixed but dynamic cyclic witness:',nofixed)
    print('two-fixed witness:',multifixed)
    print('same possible event support, different normalized laws:',pU,pW)
    print('PASS all exhaustive checks')
    print('NEG: static consistency is neither necessary nor sufficient to pick a unique JA')
    print('LIMIT: pre-given anonymous states, functions, clock order and probabilities REP')
if __name__=='__main__':main()
