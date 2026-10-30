#!/usr/bin/env python3
"""Vega 2026-10-30: Svanhild's TWO different 3-bit examples re-examined.

Standard-library exact exhaustive experiment; known math in selected REPs.
Physical witness, phase, bath prep, independent coins and tests are ALL
explicit modelling assumptions. No GEN, no phenomenal-consciousness proof.
"""
from collections import Counter
from fractions import Fraction
from itertools import product

B = (0, 1)
S = tuple(product(B, repeat=3))
ZERO = (0, 0, 0)

# Svanhild's original deterministic alternatives, not Vega's inventions.
def F(s):
    a, b, c = s
    return (c, a, 1 ^ b)

def G(s):
    a, b, c = s
    return (c, a, 1 ^ a ^ b ^ c)

def word(f, s, length):
    w = []
    for _ in range(length):
        w.append(s[1])            # physically accessible local b BEFORE contact
        s = f(s)
    return tuple(w)

assert len({F(s) for s in S}) == len(S)
assert len({G(s) for s in S}) == len(S)

# A local b-stream with 3 samples reveals the 3 initially hidden bits,
# when the data are maintained and the contact schedule is genuinely valid.
for s in S:
    b0, b1, b2 = word(F, s, 3)
    assert (b1, b0, b2) == s
    assert word(F, s, 3) == word(G, s, 3)
    f6 = word(F, s, 6)
    g6 = word(G, s, 6)
    assert f6[3:] == tuple(1 ^ x for x in f6[:3])
    assert g6[3] == (1 ^ g6[0] ^ g6[1] ^ g6[2])
    assert g6[4:] == g6[:2]

intersections = {}
for length in range(1, 7):
    wsF = {word(F, s, length) for s in S}
    wsG = {word(G, s, length) for s in S}
    intersections[length] = len(wsF & wsG)
assert intersections == {1: 2, 2: 4, 3: 8, 4: 4, 5: 2, 6: 0}
# No full-state preparation knowledge is required once 6 samples are
# physically held: the two *sets* of words are disjoint.
assert not ({word(F, s, 6) for s in S} & {word(G, s, 6) for s in S})

# The physically embodied 6-slot observer uses the same event as the source.
# Read of b is CNOT into a present memory slot. Phase itself is a modelled
# internal 6-state register, not a free global clock. The joint update is a
# permutation of 8 * 64 * 6 = 3072 physical represented fullstates.
def witness_event(f, full):
    s, bits, phase = full
    newbits = bits ^ (s[1] << phase)
    return (f(s), newbits, (phase + 1) % 6)

fullstates = tuple((s, bits, phase) for s in S
                   for bits in range(64) for phase in range(6))
assert len(fullstates) == 3072
for f in (F, G):
    assert len({witness_event(f, v) for v in fullstates}) == 3072
    for s in S:
        full = (s, 0, 0)              # physically prepared blank witness
        for _ in range(6):
            full = witness_event(f, full)
        assert full[1] == sum(b << k for k, b in enumerate(word(f, s, 6)))
        assert full[2] == 0

# A reversible physically registered final decision is possible only after a
# new prebuilt comparator contact. Its truth table KNOWS the two selected
# alternative law families; this is not autonomous discovery.
G_record_words = {sum(bit << k for k,bit in enumerate(word(G,s,6))) for s in S}
def classify_record(mem, d):
    return (mem, d ^ int(mem in G_record_words))
assert len({classify_record(m,d) for m in range(64) for d in B}) == 128
for f, expected in ((F, 0), (G, 1)):
    for s in S:
        final=(s,0,0)
        for _ in range(6):
            final=witness_event(f,final)
        record, decision=classify_record(final[1],0)
        assert record==final[1] and decision==expected

# Svanhild's DIFFERENT stochastic model, not the deterministic F/G pair.
# With a new independent uniform bath coin u every event:
# h=0 => both a,b unchanged or both flipped; h=1 => exactly one flipped;
# h changes according to the PRE-event a AND b.
def stochastic_contact(s, u):
    a, b, h = s
    return (a ^ u, b ^ u ^ h, h ^ (a & b))

# Each individual observed stream is independent uniform data in this REP.
# Enumerate 8 fixed fullstates and all 2^4 independent coin histories.
for initial in S:
    for component in (0, 1):
        observed = Counter()
        for us in product(B, repeat=4):
            cur = initial
            stream = []
            for u in us:
                cur = stochastic_contact(cur, u)
                stream.append(cur[component])
            observed[tuple(stream)] += 1
        assert len(observed) == 16
        assert set(observed.values()) == {1}

# Yet the collective parity two steps hence is EXACTLY the current OR.
# Old pair plus current pair is sufficient to infer h_current; current
# observed pair alone is not sufficient for one-step pair prediction.
collective_cases = 0
for s in S:
    a, b, h = s
    for u, v in product(B, repeat=2):
        next_s = stochastic_contact(s, u)
        two_s = stochastic_contact(next_s, v)
        assert two_s[0] ^ two_s[1] == a | b
        oldparity = a ^ b
        nextparity = next_s[0] ^ next_s[1]
        inferred_h_next = oldparity ^ nextparity ^ (a & b)
        assert inferred_h_next == next_s[2]
        collective_cases += 1
assert collective_cases == 32

# Any arbitrary stochastic map f(s,u) admits a ONE-contact permutation
# dilation on (s,scratch,u), with an initially blank 3-bit scratch:
# T(s,z,u)=(z XOR f(s,u),s,u).  It retains the OLD s instead of erasing it.
def reversible_dilation(s, z, u):
    future = stochastic_contact(s, u)
    return tuple(z[i] ^ future[i] for i in range(3)), s, u

all_dilation = [(s,z,u) for s in S for z in S for u in B]
assert len(all_dilation) == 128
assert len({reversible_dilation(*x) for x in all_dilation}) == 128
for s in S:
    for u in B:
        new_s, old_s, coin = reversible_dilation(s, ZERO, u)
        assert new_s == stochastic_contact(s, u)
        assert old_s == s and coin == u

# CRITICAL NEG: Applying the same physical permutation a second time without
# fresh blank scratch and fresh independent coin FAILS to reproduce the
# 2-step stochastic transition probabilities. No free repeated preparation.
def tv(P, Q):
    return sum(abs(P.get(x,Fraction(0))-Q.get(x,Fraction(0)))
               for x in P.keys() | Q.keys()) / 2

failures = []
for initial in S:
    expected = Counter(stochastic_contact(stochastic_contact(initial,u),v)
                       for u,v in product(B, repeat=2))
    reuse = Counter(reversible_dilation(*reversible_dilation(initial,ZERO,u))[0]
                    for u in B)
    difference = tv({x: Fraction(y,4) for x,y in expected.items()},
                    {x: Fraction(y,2) for x,y in reuse.items()})
    failures.append(difference)
assert set(failures) == {Fraction(1,2), Fraction(1)}
assert sum(x == Fraction(1) for x in failures) == 6

print('PASS: Svanhild F/G pair checked on all 8 fine states')
print('PASS: local b-only histories reveal fine state in 3 prepared, counted contacts')
print('PASS: overlap of unknown-prep b words by length:', intersections)
print('PASS: 6 old-b events distinguish F vs G without known initial fine state')
print('PASS: 2 full 3072-state reversible physical witness permutations')
print('PASS: reversible 128-state physically written decision via precompiled gate')
print('PASS: each separate a/b stream IID uniform over all 8 states x 16 4-coin histories')
print('PASS: 32 two-step histories satisfy p_(t+2) = a_t OR b_t')
print('PASS: 128-state reversible one-event bath dilation saves previous fine state')
print('NEG: no-reset/no-new-coin second step TV distances:', [str(x) for x in failures])
print('LIMITS: selected gates, phase clock, blank record, baths and coin prep; not GTRCM GEN')

