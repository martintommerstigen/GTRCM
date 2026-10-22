#!/usr/bin/env python3
"""GTRCM / Tuva Rolf: irreversible moving memory and repertoire leakage.
Finite REP/DER/DEM/NEG toy only; ring/scheduler NOT ontological primitives.
Python >= 3.10 standard library; deterministic exhaustive checks.
"""
from itertools import product
from fractions import Fraction
from math import comb

N = 4
STATES = list(product((0, 1), repeat=N))


def T(s, i):
    """Directed local irreversible 10->01 swap on cyclic edge i->i+1."""
    j = (i + 1) % N
    if s[i] and not s[j]:
        t = list(s)
        t[i], t[j] = 0, 1
        return tuple(t)
    return s


def A(s):
    t = list(s)
    t[0] = 1
    return tuple(t)


def B(s):
    t = list(s)
    if s[0]:
        t[1] = 1
    return tuple(t)


def U(s, i, bit):
    t = list(s)
    t[i] = bit
    return tuple(t)


def reachable(s):
    seen, pending = {s}, [s]
    while pending:
        current = pending.pop()
        for i in range(N):
            nxt = T(current, i)
            if nxt not in seen:
                seen.add(nxt)
                pending.append(nxt)
    return seen


def verify_sector(k):
    states = [s for s in STATES if sum(s) == k]
    assert len(states) == comb(N, k)
    assert all(reachable(s) == set(states) for s in states)
    assert all({s[i] for s in states} == {0, 1} for i in range(N))
    # Probability of each target after an equally likely edge attempt,
    # starting from the uniform distribution on S_k.
    for target in states:
        prob = sum((Fraction(1, len(states) * N)
                    for source in states for i in range(N)
                    if T(source, i) == target), Fraction(0))
        assert prob == Fraction(1, len(states))
    marginal = Fraction(sum(s[0] for s in states), len(states))
    edge_flux = Fraction(sum(s[0] == 1 and s[1] == 0 for s in states),
                         len(states))
    assert marginal == Fraction(k, N)
    assert edge_flux == Fraction(k * (N-k), N*(N-1))
    return len(states), marginal, edge_flux


def transitions_with_reset(s, p):
    """One attempted operation: random T with 1-p, random U with p."""
    out = {t: Fraction(0) for t in STATES}
    for i in range(N):
        out[T(s, i)] += (1-p) * Fraction(1, N)
        for bit in (0, 1):
            out[U(s, i, bit)] += p * Fraction(1, 2*N)
    assert sum(out.values()) == 1
    return out


def verify_leakage(p):
    matrix = {s: transitions_with_reset(s, p) for s in STATES}
    # Double stochasticity: uniform measure is stationary.
    for target in STATES:
        assert sum(matrix[s][target] for s in STATES) == 1
    for s in STATES:
        expected_k = sum(prob * sum(t) for t, prob in matrix[s].items())
        assert expected_k == 2 + (sum(s)-2) * (1-p/Fraction(N))
    return matrix


def main():
    z = (0, 0, 0, 0)
    ab, ba = B(A(z)), A(B(z))
    assert ab == (1, 1, 0, 0)
    assert ba == (1, 0, 0, 0)
    for f in (A, B):
        assert all(f(f(s)) == f(s) for s in STATES)
        assert len({f(s) for s in STATES}) < len(STATES)
    for i in range(N):
        assert all(T(T(s, i), i) == T(s, i) for s in STATES)
        assert len({T(s, i) for s in STATES}) < len(STATES)
        assert all(sum(T(s, i)) == sum(s) for s in STATES)
    print("order-dependent preparation: AB", ab, "BA", ba)
    for k in (1, 2, 3):
        print("sector", k, ":", verify_sector(k))

    # Exact local balance over a long externally fair attempt sequence.
    current = ab
    fluxes = [0]*N
    for step in range(12000):
        i = step % N
        nxt = T(current, i)
        if nxt != current:
            fluxes[i] += 1
        current = nxt
        for j in range(N):
            assert current[j]-ab[j] == fluxes[(j-1)%N]-fluxes[j]
    assert fluxes == [2000]*4
    print("round-robin successful moves on all edges:", fluxes)

    p = Fraction(2, 25)  # p=0.08 chance of a reset attempt
    verify_leakage(p)
    factor = 1-float(p)/N
    print("contraction factor", factor)
    for m in (0, 10, 50, 100, 500):
        print("attempts", m, "expected count contrast", factor**m,
              "chance of no reset attempts", (1-float(p))**m)
    assert (1-p/Fraction(N))**100 == Fraction(49, 50)**100
    # Full local rewritability destroys all nonconstant exact invariants:
    # from any state all 16 targets are reachable in at most 4 resets.
    for initial in STATES:
        for target in STATES:
            state = initial
            for i in range(N):
                state = U(state, i, target[i])
            assert state == target
    print("16x16 all-to-all reset reachability: PASS")
    print("PASS")


if __name__ == "__main__":
    main()
