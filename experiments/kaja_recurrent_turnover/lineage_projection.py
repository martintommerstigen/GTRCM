#!/usr/bin/env python3
"""Exact projection test: self-repair vs new-lineage replacement.
Observational equality is relative to energy-only probes. REP/DER/NEG.
Python stdlib only; run from its containing directory.
"""
from itertools import product
from collections import defaultdict
from fractions import Fraction as F

def projected_paths(B,start,p,N,replacement):
    probs=defaultdict(F)
    for rewards in product((0,2),repeat=N):
        likelihood=F(1);e=start;lineage=0;energies=[e]
        for r in rewards:
            likelihood*=p if r==2 else (1-p)
            nxt=min(B,e-1+r)
            if nxt==0:
                nxt=B
                if replacement:lineage+=1
            e=nxt;energies.append(e)
        probs[tuple(energies)]+=likelihood
    return dict(probs)

def no_exhaustion(B,start,p,N):
    total=F(0)
    for rewards in product((0,2),repeat=N):
        likelihood=F(1);e=start;alive=True
        for r in rewards:
            # Always weight the entire random word, including unused
            # future outcomes after absorption, rather than duplicating
            # an unweighted prefix for each possible suffix.
            likelihood*=p if r==2 else (1-p)
            if alive:
                e=min(B,e-1+r)
                if e==0:alive=False
        if alive:total+=likelihood
    return total

def lineage_changed(B,start,p,N):
    total=F(0)
    for rewards in product((0,2),repeat=N):
        likelihood=F(1);e=start;changed=False
        for r in rewards:
            likelihood*=p if r==2 else 1-p
            nxt=min(B,e-1+r)
            if nxt==0:nxt=B;changed=True
            e=nxt
        if changed:total+=likelihood
    return total

def run():
    B=3;p=F(3,4);tests=0
    for start in (1,2,3):
        for N in range(9):
            repair=projected_paths(B,start,p,N,False)
            replace=projected_paths(B,start,p,N,True)
            assert repair==replace,(start,N)
            assert sum(repair.values())==1,(start,N)
            tests+=2
    for N in range(1,9):
        assert lineage_changed(B,B,p,N)==1-no_exhaustion(B,B,p,N),N
        tests+=1
    assert projected_paths(3,1,p,1,False)[(1,3)]==F(1,4)
    tests+=1
    assert tests==63,tests
    print('PASS',tests,'exact finite-path projection and lineage checks')
    print('Lineage replacement by eight renewals',float(lineage_changed(B,B,p,8)))

if __name__=="__main__":run()
