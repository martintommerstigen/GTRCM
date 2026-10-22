#!/usr/bin/env python3
"""Tuva Rolf / GTRCM: operational differentiation, symmetry and mutual response.

Finite REP/DER/DEM/NEG only; does not derive ontology, time, or observers.
Python >=3.10 standard library; exact rational and exhaustive controls.
"""
from fractions import Fraction as F
from itertools import product
from math import log2, isclose

BITS=(0,1)
PAIRS=tuple(product(BITS,repeat=2))
TRIPLES=tuple(product(BITS,repeat=3))


def swap(s): return s[1],s[0]


def symmetry_test():
    maps=[]
    for outputs in product(PAIRS,repeat=4):
        mapping=dict(zip(PAIRS,outputs))
        if all(mapping[swap(s)]==swap(mapping[s]) for s in PAIRS):
            maps.append(mapping)
    assert len(maps)==16
    assert all(m[(0,0)] in ((0,0),(1,1)) for m in maps)
    assert all(m[(1,1)] in ((0,0),(1,1)) for m in maps)
    # Symmetric stochastic outcomes may differ within an individual event.
    random_out={(0,1):F(1,2),(1,0):F(1,2)}
    assert all(random_out.get(s,F(0))==random_out.get(swap(s),F(0)) for s in PAIRS)
    return len(maps)


def coupled_step(z):
    x,h,p=z
    return (h,x^p,p^h)


def evolve(z,steps):
    for _ in range(steps): z=coupled_step(z)
    return z


def gf2_rank(rows):
    rows=list(rows); rank=0
    for b in (2,1,0):
        pivot=next((i for i in range(rank,len(rows)) if rows[i]&(1<<b)),None)
        if pivot is None: continue
        rows[rank],rows[pivot]=rows[pivot],rows[rank]
        for i in range(len(rows)):
            if i!=rank and rows[i]&(1<<b): rows[i]^=rows[rank]
        rank+=1
    return rank


def coupling_test():
    assert len({coupled_step(z) for z in TRIPLES})==8
    traces={(x,h,p):tuple(evolve((x,h,p),t)[2] for t in range(3))
            for x,h,p in TRIPLES}
    assert traces[(0,0,0)]==(0,0,0)
    assert traces[(1,0,0)]==(0,0,1)
    assert len(set(traces.values()))==8
    for (x,h,p),(p0,p1,p2) in traces.items():
        assert p==p0 and h==(p0^p1) and x==(p0^p1^p2)
    rows=(0b001,0b011,0b110)
    assert [gf2_rank(rows[:i]) for i in (1,2,3)]==[1,2,3]
    assert [len({tuple(trace[:i]) for trace in traces.values()})
            for i in (1,2,3)]==[2,4,8]
    # All nonzero configurations share a seven-step orbit.
    visited={(0,0,0)}
    z=(0,0,1)
    for i in range(7):
        assert z not in visited
        visited.add(z); z=coupled_step(z)
    assert z==(0,0,1) and len(visited)==8
    return [2,4,8]


def marginals(joint):
    return tuple(tuple(sum(prob for z,prob in joint.items() if z[i]==v)
                       for v in BITS) for i in (0,1))


def total_variation(a,b):
    return sum(abs(a[z]-b[z]) for z in PAIRS)/2


def mutual_information(joint):
    mx,my=marginals(joint)
    return sum(float(prob)*log2(float(prob/(mx[x]*my[y])))
               for (x,y),prob in joint.items() if prob)


def independent_flip(joint,q):
    out={z:F(0) for z in PAIRS}
    for (x,y),prob in joint.items():
        for (e,f) in PAIRS:
            out[(x^e,y^f)] += prob*(q if e else 1-q)*(q if f else 1-q)
    assert sum(out.values())==1
    return out


def common_flip(joint,q):
    out={z:F(0) for z in PAIRS}
    for (x,y),prob in joint.items():
        out[(x,y)]+=(1-q)*prob
        out[(x^1,y^1)]+=q*prob
    return out


def relational_test():
    independent={z:F(1,4) for z in PAIRS}
    anticorr={(0,0):F(0),(0,1):F(1,2),(1,0):F(1,2),(1,1):F(0)}
    correlated={(0,0):F(1,2),(0,1):F(0),(1,0):F(0),(1,1):F(1,2)}
    expected=((F(1,2),F(1,2)),)*2
    assert marginals(independent)==marginals(anticorr)==marginals(correlated)==expected
    assert total_variation(anticorr,independent)==F(1,2)
    assert isclose(mutual_information(independent),0,abs_tol=1e-14)
    assert isclose(mutual_information(anticorr),1,abs_tol=1e-14)
    assert isclose(mutual_information(correlated),1,abs_tol=1e-14)
    assert {(x,y^1):v for (x,y),v in anticorr.items()}==correlated

    q=F(1,10)
    observed=independent_flip(anticorr,q)
    comparison=independent_flip(independent,q)
    assert sum(p for (x,y),p in observed.items() if x!=y)==F(41,50)
    assert total_variation(observed,comparison)==F(8,25)
    assert isclose(mutual_information(observed),0.319922954,abs_tol=1e-9)
    assert common_flip(anticorr,q)==anticorr

    # One indivisible active reading event: (x,y,d)->(x,x,d xor x xor y)
    # The detector records OLD relation, while pair itself is changed.
    after={z:F(0) for z in PAIRS}
    recorded={0:F(0),1:F(0)}
    for (x,y),prob in anticorr.items():
        after[(x,x)]+=prob
        recorded[x^y]+=prob
    assert after==correlated
    assert recorded=={0:F(0),1:F(1)}
    return float(total_variation(observed,comparison)),mutual_information(observed)


def main():
    print("equivariant deterministic rules:",symmetry_test(),"/256")
    print("observable p-trace equivalence classes:",coupling_test())
    tv,mi=relational_test()
    print("independent 10% flips: total-variation distinction =",tv)
    print("mutual information after noisy coupling =",round(mi,9),"bits")
    print("common-mode flips: joint anticorrelation preserved")
    print("active measurement: recorded parity preserved while pair relation changed")
    print("PASS")


if __name__=="__main__": main()
