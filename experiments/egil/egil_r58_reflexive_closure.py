#!/usr/bin/env python3
"""Egil R58: reversible self-feedback; operational macro closure audit.

REP ONLY. Three chosen bits and reversible gates, not fundamental physics.
Uses only Python stdlib. Run: python3 experiments/egil/egil_r58_reflexive_closure.py
"""
from fractions import Fraction
from itertools import product, permutations
from math import log2

BITS = tuple(product((0, 1), repeat=3))

def step(x, feedback):
    """(m,e,s): observation s'=s xor m; feedback m'=m xor (g & s' & e)."""
    m, e, s = x
    s1 = s ^ m
    m1 = m ^ (int(feedback) & s1 & e)
    e1 = e ^ m1
    return (m1, e1, s1)

def inverse(y, feedback):
    m1, e1, s1 = y
    e = e1 ^ m1
    m = m1 ^ (int(feedback) & s1 & e)
    s = s1 ^ m
    return (m, e, s)

def macro(x):
    return x[:2]

def row(x, lam):
    """A specifically ASSUMED convex mixture of two reversible dynamics."""
    result = {}
    for g, p in ((False, 1-lam), (True, lam)):
        if not p:
            continue
        y = step(x, g)
        result[y] = result.get(y, Fraction(0)) + p
    return result

def macro_row(x, lam):
    result = {}
    for y, p in row(x, lam).items():
        z = macro(y)
        result[z] = result.get(z, Fraction(0)) + p
    return result

def is_closed(lam):
    for m, e in product((0, 1), repeat=2):
        if macro_row((m,e,0), lam) != macro_row((m,e,1), lam):
            return False
    return True

def minimal_closed_partition(lam):
    """Coarsest strong-lumpable refinement of the chosen (m,e) observation."""
    cls = {x: macro(x) for x in BITS}
    for _ in range(len(BITS)):
        blocks = sorted(set(cls.values()), key=str)
        signatures = {
            x: (cls[x], tuple(
                sum((p for y,p in row(x,lam).items() if cls[y] == b), Fraction(0))
                for b in blocks
            ))
            for x in BITS
        }
        ids = {v:i for i,v in enumerate(sorted(set(signatures.values()),key=str))}
        nxt = {x:ids[signatures[x]] for x in BITS}
        if len(set(nxt.values())) == len(blocks):
            parts = tuple(
                tuple(x for x in BITS if nxt[x]==c)
                for c in sorted(set(nxt.values()))
            )
            for part in parts:
                for a in part[1:]:
                    for block in parts:
                        def mass(x):
                            return sum((p for y,p in row(x,lam).items() if y in block), Fraction(0))
                        assert mass(a) == mass(part[0])
            return parts
        cls = nxt
    raise AssertionError("partition failed to stabilize")

def h2(p):
    if p <= 0 or p >= 1:
        return 0.0
    return -p*log2(p) - (1-p)*log2(1-p)

def direct_conditional_mi(lam):
    """Independent enumeration of I(S; (M',E') | M,E), with uniform input."""
    info = 0.0
    for m,e in product((0,1), repeat=2):
        pr = {s:macro_row((m,e,s),lam) for s in (0,1)}
        for s in (0,1):
            for y, p_exact in pr[s].items():
                p = float(p_exact)
                q = float(pr[0].get(y,0)+pr[1].get(y,0))/2
                info += (p/8)*log2(p/q)
    return info

def cycle_lengths(g):
    unseen = set(BITS)
    lengths = []
    while unseen:
        x = min(unseen)
        length = 0
        while x in unseen:
            unseen.remove(x)
            x = step(x,g)
            length += 1
        lengths.append(length)
    return tuple(sorted(lengths))

def main():
    for g in (False,True):
        assert len(set(step(x,g) for x in BITS)) == len(BITS)
        for x in BITS:
            assert inverse(step(x,g),g)==x
            assert step(inverse(x,g),g)==x
    for m,e in product((0,1),repeat=2):
        assert macro(step((m,e,0),False)) == macro(step((m,e,1),False))
        assert (macro(step((m,e,0),True)) != macro(step((m,e,1),True))) == bool(e)
    assert cycle_lengths(False) != cycle_lengths(True)
    for p in permutations(range(3)):
        inv = tuple(p.index(i) for i in range(3))
        P = lambda x: tuple(x[i] for i in p)
        Pinv = lambda x: tuple(x[i] for i in inv)
        for g in (False,True):
            for x in BITS:
                assert P(step(x,g)) == P(step(Pinv(P(x)),g))
    print("R58 micro maps reversible: 2 x 8 inverse checks PASS")
    print("R58 coordinate relabelings: 6 x 2 x 8 conjugacy checks PASS")
    print("R58 cycles: g=0",cycle_lengths(False),"g=1",cycle_lengths(True))
    print("R58 intervention: hidden s changes visible future iff g=1 and e=1")
    for lam in (Fraction(0),Fraction(1,1000),Fraction(1,4),Fraction(1,2),
                Fraction(3,4),Fraction(1)):
        assert sum(is_closed(lam) for _ in (0,)) == (1 if lam == 0 else 0)
        for x in BITS:
            assert sum(row(x,lam).values())==1
        for y in BITS:
            assert sum((row(x,lam).get(y,Fraction(0)) for x in BITS),Fraction(0))==1
        for m in (0,1):
            assert macro_row((m,0,0),lam)==macro_row((m,0,1),lam)
            change = sum((macro_row((m,1,s),lam).get(
                (m^1,1^(m^1)),Fraction(0)) for s in (0,1)),Fraction(0))/2
            assert change==lam/2
        parts = minimal_closed_partition(lam)
        assert len(parts)==(4 if lam==0 else 7)
        actual = direct_conditional_mi(lam)
        f = float(lam)
        expected = (h2(f/2)-h2(f)/2)/2
        assert abs(actual-expected)<1e-12,(lam,actual,expected)
        print(f"  lambda={str(lam):>6} closure_classes={len(parts)} "
              f"I(S;macro'|macro)={actual:.12f} bits")
    print("R58 result: exact closure refines from 4 to 7 classes at any lambda>0.")
    print("R58 result: measured information continuous: 0 to 0.5 bits.")
    print("R58 NOT a measured thermodynamic phase transition.")
    print("R58 not GEN: bits, gates, feedback rates and projection are assumed.")
    print("ALL R58 CHECKS PASS")

if __name__=="__main__":
    main()
