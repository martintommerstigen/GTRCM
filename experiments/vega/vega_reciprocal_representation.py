#!/usr/bin/env python3
"""Vega 2026-10-29: exact reversible source/observer/representation tests.

Selected binary toy models (REP), not GEN, phenomenology or actual AI states.
Standard-library only, exhaustive in all represented finite states.
"""
from itertools import product
from fractions import Fraction

BITS = (0, 1)
PAIRS = tuple(product(BITS, repeat=2))
TRIPLES = tuple(product(BITS, repeat=3))

def mul(A, x):
    a,b,c,d = A
    s,r = x
    return ((a*s) ^ (b*r), (c*s) ^ (d*r))

def inv_2(A):
    a,b,c,d = A
    return (a*d ^ b*c) == 1

GL2 = tuple(A for A in product(BITS, repeat=4) if inv_2(A))
assert len(GL2) == 6
# x = present source difference; r = physically current representation register.
# Both updates meet the exact first-read requirement (x,0) -> (x,x).
FIRST_READ = tuple(A for A in GL2 if all(mul(A,(x,0)) == (x,x) for x in BITS))
assert len(FIRST_READ) == 2
F = (1,1,1,0)  # (x XOR r, x): feedback changes source after a record is present.
G = (1,0,1,1)  # (x, x XOR r): source invariant; second read clears record.
assert set(FIRST_READ) == {F,G}

def iterate(A, initial, n):
    for _ in range(n):
        initial = mul(A, initial)
    return initial

for initial in PAIRS:
    assert iterate(F, initial, 3) == initial  # genuine reversible three-cycle
    assert iterate(G, initial, 2) == initial  # genuine reversible two-cycle
for x in BITS:
    assert iterate(F,(x,0),1) == iterate(G,(x,0),1) == (x,x)
assert iterate(F,(1,0),2) == (0,1)
assert iterate(G,(1,0),2) == (1,0)

# Add a third physically transforming present witness w, in the SAME event.
# w' = w XOR new_r, so it is an accumulating finite register, not an oracle.
def coupled(A, state):
    x,r,w = state
    xnew,rnew = mul(A,(x,r))
    return (xnew,rnew,w ^ rnew)

def iterate_coupled(A,s,n):
    for _ in range(n):
        s = coupled(A,s)
    return s

for A in (F,G):
    assert len({coupled(A,s) for s in TRIPLES}) == 8 # exact physical bijection
for x in BITS:
    assert iterate_coupled(F,(x,0,0),1) == iterate_coupled(G,(x,0,0),1)
assert iterate_coupled(F,(1,0,0),1) == (1,1,1)
assert iterate_coupled(G,(1,0,0),1) == (1,1,1)
assert iterate_coupled(F,(1,0,0),2) == (0,1,0)
assert iterate_coupled(G,(1,0,0),2) == (1,0,1)

# A universal one-step physical register cannot both preserve the source,
# overwrite an arbitrary initially unknown r to x, and remain bijective.
# A physically prepared blank r=0 admits a reversible XOR recording instead.
def xor_record(x,r):
    return x, x ^ r
assert len({xor_record(s,r) for s,r in PAIRS}) == 4
assert all(xor_record(x,0) == (x,x) for x in BITS)
assert any(xor_record(x,1) != (x,x) for x in BITS)
for x in BITS:
    assert len({(x,x) for r in BITS}) == 1  # overwrite would merge 2 distinct inputs
# Without blank preparation and with independent uniform r, readout r' is
# statistically independent of x, despite exactly reversible event.
for x in BITS:
    assert tuple(sorted(Fraction(sum(xor_record(x,r)[1] == b for r in BITS),2)
                              for b in BITS)) == (Fraction(1,2),Fraction(1,2))
# The alternative reversible physical contact F writes old source x into r'
# even for arbitrary r -- at the cost of generally changing physical x'.
assert all(mul(F,(x,r))[1] == x for x,r in PAIRS)
assert mul(F,(1,1))[0] != 1

# A physically self-affecting prediction p can become false precisely
# because target AND witness respond simultaneously to the present prediction.
# This is a conditional counterstrategy, not a universal ban on self-knowledge.
def reactive(state):
    x,p,w = state
    new_x = x ^ p ^ 1
    return (new_x,p,w ^ new_x)
assert len({reactive(s) for s in TRIPLES}) == 8
for p in BITS:
    new_x,new_p,new_w = reactive((0,p,0))
    assert new_x == new_w == (1 ^ p)
    assert p != new_x
    assert new_p == p

# Crucial category boundary: statewise hazard rescaling with FIXED T_e
# preserves event-order statistics; changing F into G does NOT preserve
# the current-state response at the SECOND represented physical contact.
print('PASS: exactly 6 reversible linear binary two-register event maps')
print('PASS: exactly 2 maps perfectly record under blank preparation; both indistinguishable at event 1')
print('PASS: F order 3, G order 2, different event 2 with same present physical preparation')
print('PASS: both 3-register witness laws bijective over 8 full physical states')
print('PASS: first physically recorded states equal; second physically recorded states differ')
print('PASS: no source-preserving reversible universal overwrite without blank record or hidden sink')
print('PASS: unprepared uniformly mixed register yields no statistical source information after XOR')
print('PASS: 8-state reversible, prediction-reactive event makes both possible pre-event predictions wrong')
print('CAUTION: all gates and preparation are selected REP; no subjectivity, natural F, clock or energy GEN')
