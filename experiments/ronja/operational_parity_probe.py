#!/usr/bin/env python3
"""Ronja: a destructive observer erases a fourth-order distinction.

Exact finite test; Python standard library only.
Status: REP / DER / DEM / NEG, not fundamental GTRCM physics.

H0: four independent fair bits.
H1: uniform even-parity four-bit strings.
A passive observer of up to three original bits cannot distinguish them.
A destructive probe reads bit i and overwrites bit (i+1) mod 4 with 0.
The first probe's output AND the resulting full accessible state have the
same joint distribution under H0 and H1. Any later adaptive accessible
protocol is a common stochastic postprocessing, so it cannot separate them.

An inaccessible environment could preserve what was overwritten. This is
an operational-access no-go, not a claim that information is destroyed
in fundamental physics or that a conscious observer has been modeled.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import combinations, product

N = 4
BITS = tuple(product((0, 1), repeat=N))


def prior(even_parity=False):
    states = [x for x in BITS if not even_parity or sum(x) % 2 == 0]
    return {x: Fraction(1, len(states)) for x in states}


def marginal(probabilities, indices):
    out = defaultdict(Fraction)
    for x, weight in probabilities.items():
        out[tuple(x[i] for i in indices)] += weight
    return dict(out)


def tv(a, b):
    return sum((abs(a.get(x, 0) - b.get(x, 0))
                for x in set(a) | set(b)), Fraction()) / 2


def destructive_first(probabilities, index):
    """Return distribution of (recorded bit, entire post-probe 4-bit state)."""
    erased = (index + 1) % N
    out = defaultdict(Fraction)
    for x, weight in probabilities.items():
        post = list(x)
        post[erased] = 0
        out[(x[index], tuple(post))] += weight
    return dict(out)


def saved_bit_first(probabilities, index):
    """Stronger probe: record the erased bit before resetting it."""
    erased = (index + 1) % N
    out = defaultdict(Fraction)
    for x, weight in probabilities.items():
        post = list(x)
        post[erased] = 0
        out[((x[index], x[erased]), tuple(post))] += weight
    return dict(out)


def main():
    h0, h1 = prior(), prior(True)
    assert len(h0) == 16 and len(h1) == 8
    assert tv(h0, h1) == Fraction(1, 2)

    for k in range(N):
        for inds in combinations(range(N), k):
            assert tv(marginal(h0, inds), marginal(h1, inds)) == 0

    for index in range(N):
        first0 = destructive_first(h0, index)
        first1 = destructive_first(h1, index)
        assert tv(first0, first1) == 0
        # In contrast, an additional physically stored bit restores access.
        assert tv(saved_bit_first(h0, index),
                  saved_bit_first(h1, index)) == Fraction(1, 2)

    # Parity itself is a fourth-order test.
    assert sum(p for x, p in h0.items() if sum(x) % 2 == 0) == Fraction(1, 2)
    assert sum(p for x, p in h1.items() if sum(x) % 2 == 0) == 1

    print("PASS: 4-bit exact operational distinguishability")
    print("TV full original state:", tv(h0, h1))
    print("TV any <=3 original bits: 0")
    print("TV after first read-and-reset, including FULL poststate: 0")
    print("TV with erased bit separately recorded: 1/2")
    print("DER: no future adaptive access to that poststate can recover")
    print("the distinction without a new independent channel.")


if __name__ == "__main__":
    main()
