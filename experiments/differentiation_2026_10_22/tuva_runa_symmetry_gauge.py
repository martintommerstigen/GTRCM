#!/usr/bin/env python3
"""Tuva: independent check of Runa's final shared Z2 gauge argument.
Tuva's later counterexamples, not Runa's authored work.
REP/DER/DEM/NEG; standard Python, exhaustive finite tests.
"""
from itertools import product
from collections import Counter

B=(0,1)
PAIR=tuple(product(B,repeat=2))
TRIPLE=tuple(product(B,repeat=3))

def swap(z): return (z[1],z[0])
def complement(z): return (z[0]^1,z[1]^1)
def commute(f,t): return all(f[t(z)]==t(f[z]) for z in PAIR)

def runa_two_signals():
    count=Counter()
    for values in product(PAIR,repeat=4):
        f=dict(zip(PAIR,values))
        s,g=commute(f,swap),commute(f,complement)
        bij=len(set(f.values()))==4
        count[s,g,bij]+=1
        if s and g:
            assert all((f[z][0]^f[z][1])==(z[0]^z[1]) for z in PAIR)
    def query(pred):
        return sum(n for (s,g,bij),n in count.items() if pred(s,g,bij))
    assert query(lambda s,g,b: True)==256
    assert (query(lambda s,g,b:s),query(lambda s,g,b:s and b))==(16,4)
    assert (query(lambda s,g,b:g),query(lambda s,g,b:g and b))==(16,8)
    assert (query(lambda s,g,b:s and g),query(lambda s,g,b:s and g and b))==(4,4)
    print("Runa two-signal symmetry counts: PASS")

def gauge(z,u,v):
    a,b,phi=z
    return a^u,b^v,phi^u^v

def parity(z):return z[0]^z[1]^z[2]

def extended_system():
    group=tuple(product(B,repeat=2))
    orbits={frozenset(gauge(z,*g) for g in group) for z in TRIPLE}
    assert len(orbits)==2 and all(len(o)==4 for o in orbits)
    assert all(parity(gauge(z,*g))==parity(z) for z in TRIPLE for g in group)
    counts=Counter()
    for image0,image1 in product(TRIPLE,repeat=2):
        f={}
        for rep,img in [((0,0,0),image0),((0,0,1),image1)]:
            for g in group:
                z=gauge(rep,*g)
                assert z not in f
                f[z]=gauge(img,*g)
        assert len(f)==8
        assert all(f[gauge(z,*g)]==gauge(f[z],*g) for z in TRIPLE for g in group)
        preserved=all(parity(f[z])==parity(z) for z in TRIPLE)
        bijective=len(set(f.values()))==8
        counts[preserved,bijective]+=1
    assert sum(counts.values())==64
    assert sum(v for (p,b),v in counts.items() if p)==16
    assert sum(v for (p,b),v in counts.items() if b)==32
    f=lambda z:(z[0],z[1],z[2]^1)
    assert all(f(gauge(z,*g))==gauge(f(z),*g) and
               parity(f(z))==1^parity(z) for z in TRIPLE for g in group)
    print("Gauge-equivariant selfmaps 64; invariant-preserving 16: PASS")

def triangle():
    states=list(product(B,repeat=6))
    def act(z,u):
        a,b,c,x,y,w=z
        i,j,k=u
        return a^i,b^j,c^k,x^i^j,y^j^k,w^k^i
    def invariants(z):
        a,b,c,x,y,w=z
        return a^b^x,b^c^y,c^a^w
    orbitclasses={}
    for z in states:
        r=invariants(z)
        orbitclasses.setdefault(r,set()).add(z)
        assert (r[0]^r[1]^r[2])==(z[3]^z[4]^z[5])
        for u in product(B,repeat=3):
            assert invariants(act(z,u))==r
    assert len(orbitclasses)==8
    assert all(len(v)==8 for v in orbitclasses.values())
    def local_repair(z):
        a,b,c,x,y,w=z
        return a,b,c,x^(a^b^x),y,w
    for z in states:
        for u in product(B,repeat=3):
            assert local_repair(act(z,u))==act(local_repair(z),u)
        before=invariants(z)
        after=invariants(local_repair(z))
        assert after==(0,before[1],before[2])
    print("Z2 triangle: 8 gauge orbits and holonomy-changing local update: PASS")

if __name__=="__main__":
    runa_two_signals()
    extended_system()
    triangle()
    print("PASS")
