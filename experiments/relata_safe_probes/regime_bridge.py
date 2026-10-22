#!/usr/bin/env python3
"""Finite-model audit for GTRCM cross-regime continuation and preparation.
REP / DER / NEG only. Standard Python library. No claims of physical GEN.
"""
from collections import deque
from fractions import Fraction


def kernel_fixed_point(m, B, d, R, rmin=1):
    states = {(j, r) for j in range(m + 1) for r in range(rmin, B + 1)}
    W = set(states)
    while True:
        nxt = set()
        for j, r in W:
            after_0 = (min(m, j + 1), r - d)
            after_1 = (0, min(B, r - d + R))
            if after_0 in W or (j == m and after_1 in W):
                nxt.add((j, r))
        if nxt == W:
            return W
        W = nxt


def kernel_theorem(m, B, d, R, rmin=1):
    if R < (m + 1) * d or B < rmin + m * d:
        return set()
    return {
        (j, r)
        for j in range(m + 1)
        for r in range(rmin + (m - j) * d, B + 1)
    }


def shortest_prepared_transition(m0, m1, B, d, R, j0, r0, rmin=1):
    """Belief-BFS: old ready class hides new saturated ages."""
    assert m1 > m0
    ages = frozenset(range(m0, m1 + 1)) if j0 == m0 else frozenset((j0,))
    start = (j0, ages, r0)
    queue = deque([(start, 0)])
    seen = {start}
    viable_new = kernel_theorem(m1, B, d, R, rmin)
    while queue:
        (old_j, new_ages, r), steps = queue.popleft()
        if all((j, r) in viable_new for j in new_ages):
            return steps
        for event in (0, 1):
            if event == 1 and old_j != m0:
                continue
            new_r = min(B, r - d + event * R)
            if new_r < rmin:
                continue
            next_old = min(m0, old_j + 1) if event == 0 else 0
            next_ages = frozenset(
                min(m1, j + 1) if event == 0 else 0 for j in new_ages
            )
            state = (next_old, next_ages, new_r)
            if state not in seen:
                seen.add(state)
                queue.append((state, steps + 1))
    return None


def proposed_input_statistics(m, p):
    """Rates if Bernoulli proposal process hypothetically runs forever."""
    p = Fraction(p)
    ready = 1 / (1 + m * p)
    accepted = p * ready
    rejected = p - accepted
    return ready, accepted, rejected


def audit():
    fixed_tests = 0
    for m in range(7):
        for B in range(1, 13):
            for d in range(1, 5):
                for R in range(18):
                    assert kernel_fixed_point(m, B, d, R) == kernel_theorem(
                        m, B, d, R
                    ), (m, B, d, R)
                    fixed_tests += 1
    assert fixed_tests == 6048

    transition_tests = 0
    not_immediate = 0
    for m0 in range(1, 4):
        for m1 in range(m0 + 1, 7):
            for d in range(1, 4):
                for factor in (m1 + 1, m1 + 3):
                    R = factor * d
                    for B in (1 + m1 * d, 2 + m1 * d):
                        for stage, reserve in kernel_theorem(m0, B, d, R):
                            steps = shortest_prepared_transition(
                                m0, m1, B, d, R, stage, reserve
                            )
                            assert steps is not None and steps <= m0 + 1
                            direct = reserve >= 1 + (m1 - stage) * d
                            assert (steps == 0) == direct
                            transition_tests += 1
                            not_immediate += bool(steps)
    assert (transition_tests, not_immediate) == (3468, 2016)

    assert proposed_input_statistics(1, Fraction(1, 2)) == (
        Fraction(2, 3), Fraction(1, 3), Fraction(1, 6)
    )
    assert proposed_input_statistics(2, Fraction(1, 2)) == (
        Fraction(1, 2), Fraction(1, 4), Fraction(1, 4)
    )
    assert proposed_input_statistics(3, Fraction(1, 2)) == (
        Fraction(2, 5), Fraction(1, 5), Fraction(3, 10)
    )

    # Old clear state fails immediate update but passes a one-event preparation.
    assert (1, 1) in kernel_theorem(1, 3, 1, 3)
    assert shortest_prepared_transition(1, 2, 3, 1, 3, 1, 1) == 1
    assert shortest_prepared_transition(1, 2, 3, 1, 3, 0, 2) == 2

    # Old mode viable with R=2, but new m=2 never viable under that R.
    assert kernel_theorem(2, 100, 1, 2) == set()
    return fixed_tests, transition_tests, not_immediate


if __name__ == "__main__":
    a, b, c = audit()
    print("fixed-point crosschecks:", a)
    print("old viable states checked for safe preparations:", b)
    print("safe preparable but not immediately viable:", c)
    print("PASS")
