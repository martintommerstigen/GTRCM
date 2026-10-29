#!/usr/bin/env python3
"""Svanhild 2026-10-29: exact/finite checks for a conditional GTRCM audit.

Only a represented finite model is tested. No ontology or empirical physics
is generated. Standard algebra/Markov results are not claimed as novel.
Python 3 standard library only.
"""
from fractions import Fraction
from itertools import product
from math import log

S = list(product((0, 1), repeat=3))

def law_A(s):
    a, b, c = s
    return (c, a, 1 ^ b)

def law_B(s):
    a, b, c = s
    return (c, a, 1 ^ a ^ b ^ c)

def cycle_lengths(f):
    seen = set()
    lengths = []
    for s in S:
        if s in seen:
            continue
        cur, n = s, 0
        while cur not in seen:
            seen.add(cur)
            cur = f(cur)
            n += 1
        assert cur == s
        lengths.append(n)
    return sorted(lengths)

def dynamics_checks():
    assert len({law_A(s) for s in S}) == len(S)
    assert len({law_B(s) for s in S}) == len(S)
    assert all(law_A(s) != s and law_B(s) != s for s in S)
    assert cycle_lengths(law_A) == [2, 6]
    assert cycle_lengths(law_B) == [4, 4]
    # These distinct cycle decompositions cannot be related by a relabelling.
    # A coarse observing register b is not an autonomous closed macro-law:
    s0, s1 = (0, 0, 0), (1, 0, 0)
    assert s0[1] == s1[1] and law_A(s0)[1] != law_A(s1)[1]
    print("PASS reversible coupled 3-bit counterlaws: A=[2,6], B=[4,4]")
    print("PASS observer-bit projection fails deterministic congruence")

def gauge_checks():
    # All physically represented channels, including clock and intervention,
    # scale together. Every next-event probability remains the same.
    for a, b, c in S:
        weights = [Fraction(1+a+b), Fraction(1+2*b+c), Fraction(2+a+c)]
        multiplier = Fraction(2+a+3*b+2*c)
        normalized = [w/sum(weights) for w in weights]
        scaled = [multiplier*w/sum(multiplier*v for v in weights) for w in weights]
        assert normalized == scaled
    print("PASS full-world state-dependent rate gauge on all 8 represented states")

def clock_cycle_checks():
    # This assumes simultaneous, non-invasive, transportable comparisons.
    ratios = {(0,1):Fraction(2), (1,2):Fraction(3), (0,2):Fraction(6)}
    assert ratios[(0,1)] * ratios[(1,2)] == ratios[(0,2)]
    contradictory = Fraction(7)
    assert ratios[(0,1)] * ratios[(1,2)] != contradictory
    print("PASS relative clock comparison: path consistent 2*3=6, inconsistent 2*3!=7")

def kl(p, q):
    return sum(x*log(x/y) for x,y in zip(p,q) if x>0)
def markov_checks():
    P = ((0.9,0.1),(0.2,0.8))
    pi = (2/3,1/3)
    assert all(abs(sum(pi[i]*P[i][j] for i in range(2))-pi[j])<1e-14 for j in range(2))
    p = (1.0,0.0)
    ds = []
    for t in range(12):
        ds.append(kl(p,pi))
        p = tuple(sum(p[i]*P[i][j] for i in range(2)) for j in range(2))
    assert all(ds[i+1] <= ds[i]+1e-14 for i in range(len(ds)-1))
    assert abs(ds[0]-0.4054651081081644)<1e-12
    assert abs(ds[1]-0.14969685277271075)<1e-12
    # But a particular coarse-grained Shannon entropy need not be monotone:
    # rotate a probability distribution on three states, then take
    # the binary projection 'in state 0' versus 'in state 1 or 2'.
    d = (0.5,0.5,0.0)
    entropy = []
    for t in range(3):
        x = d[0]
        entropy.append(-sum(z*log(z,2) for z in (x,1-x) if z>0))
        d = (d[2],d[0],d[1])
    assert entropy == [1.0,0.0,1.0]
    print("PASS conditional KL contraction:", round(ds[0],8), "->",round(ds[1],8))
    print("PASS coarse Shannon counterexample:",entropy)

if __name__ == "__main__":
    dynamics_checks()
    gauge_checks()
    clock_cycle_checks()
    markov_checks()
    print("ALL PASS (mathematical model only; no fundamental law derived)")
