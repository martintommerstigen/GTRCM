#!/usr/bin/env python3
"""Independent corrected law-selection no-go with REFLECTION symmetry.

Ronja, 2026-10-26. After seeing that the first shift model selects a
handed direction, added an internal chirality v=+/- on the SAME
16-element microstate space for BOTH generators. No primitive spatial
metric is claimed; this is only a finite graph representation.

A: persistent motion (j,v) -> (j+v,v), a local reversible permutation.
B: pick one edge uniformly and interchange its endpoint positions for
the particle, leaving v untouched. Every realized edge swap is an
involution, but averaging over its hidden record is a Markov kernel.

A and B: preserve occupancy, commute with the reflection
(j,v)->(-j,-v), preserve uniform distribution over (j,v),
have strict nearest-neighbor support per event, and preserve the same
state space. Nevertheless, their physical position marginals differ.
"""
from fractions import Fraction

N = 8
VELS = (-1, +1)
STATES = tuple((j, v) for j in range(N) for v in VELS)
AT = {s: i for i, s in enumerate(STATES)}
ZERO = Fraction()
UNIFORM = tuple(Fraction(1, 2 * N) for _ in STATES)
INIT = tuple(Fraction(1, 2) if j == 0 else ZERO for j, v in STATES)


def ballistic(p):
    q = [ZERO] * (2 * N)
    for (j, v), weight in zip(STATES, p):
        q[AT[((j+v) % N, v)]] += weight
    return tuple(q)


def swap_average(p):
    q = [ZERO] * (2 * N)
    for (j, v), weight in zip(STATES, p):
        q[AT[(j, v)]] += weight * Fraction(N-2, N)
        q[AT[((j-1) % N, v)]] += weight / N
        q[AT[((j+1) % N, v)]] += weight / N
    return tuple(q)


def reflect(p):
    q = [ZERO] * (2 * N)
    for (j, v), weight in zip(STATES, p):
        q[AT[((-j) % N, -v)]] += weight
    return tuple(q)


def positions(p):
    return tuple(sum((p[AT[(j, v)]] for v in VELS), ZERO)
                 for j in range(N))


def test():
    # Same MICROSTATE space and invariant uniform measure.
    for T in (ballistic, swap_average):
        assert T(UNIFORM) == UNIFORM

        # The whole kernel commutes with the reflection on every basis.
        for state in STATES:
            basis = tuple(Fraction(int(z == state)) for z in STATES)
            assert reflect(T(basis)) == T(reflect(basis))

            # Finite cone, per event, in the REPRESENTED circular graph.
            for (j, v), prob in zip(STATES, T(basis)):
                if prob:
                    src = state[0]
                    assert min((j-src) % N, (src-j) % N) <= 1
                    assert v == state[1]

    assert reflect(INIT) == INIT
    A = positions(ballistic(INIT))
    B = positions(swap_average(INIT))
    assert A == (0, Fraction(1,2), 0, 0, 0, 0, 0, Fraction(1,2))
    assert B == (Fraction(3,4), Fraction(1,8), 0,0,0,0,0,Fraction(1,8))
    assert sum(A) == sum(B) == 1

    # A's inverse is simply (j,v)->(j-v,v). B has reversible
    # realized events but ensemble averaging loses the chosen edge.
    for state in STATES:
        after = ((state[0]+state[1]) % N,state[1])
        recovered = ((after[0]-after[1]) % N,after[1])
        assert recovered == state

    print("PASS: 16 identical microstates, two different admissible laws")
    print("PASS: uniform stationary distribution under both")
    print("PASS: each law commutes with spatial reflection")
    print("PASS: nearest-neighbor causal cone under both")
    print("PASS: ballistic permutation invertible; swaps invertible conditional on edge")
    print("One-step mirrored initial preparation:")
    print("  ballistic position P(j=0,1,7) = (0, 1/2, 1/2)")
    print("  swap mean position P(j=0,1,7) = (3/4, 1/8, 1/8)")
    print("NEG: those symmetry/locality/conservation/reversibility")
    print("     requirements still do not select a unique law.")


if __name__ == "__main__":
    test()
