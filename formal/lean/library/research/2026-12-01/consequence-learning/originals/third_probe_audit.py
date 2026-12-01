#!/usr/bin/env python3
"""GTRCM REP/DER: matching first two coarse probes, divergent third.

All fractions are exact. Only standard-library dependencies.
These are already differentiated Markov-model representations, NOT a GEN
result for primitive relationing, persistence, learning or consciousness.
"""
from fractions import Fraction as Q

N = 6
SIGNS = tuple([Q(1)] * 3 + [Q(-1)] * 3)
R = (Q(1, 50), Q(1, 10), Q(9, 50))


def internal():
    return ((Q(0), Q(53, 100), Q(45, 100)),
            (Q(53, 100), Q(0), Q(37, 100)),
            (Q(45, 100), Q(37, 100), Q(0)))


def cross_diagonal():
    return tuple(tuple(R[i] if i == j else Q(0) for j in range(3))
                 for i in range(3))


def cross_rearranged():
    """Same individual cross rates; exchange destination pattern."""
    return ((Q(0), Q(1, 100), Q(1, 100)),
            (Q(1, 100), Q(7, 100), Q(2, 100)),
            (Q(1, 100), Q(2, 100), Q(15, 100)))


def model(cross):
    inside = internal()
    return tuple(tuple(
        inside[i % 3][j % 3] if i // 3 == j // 3
        else cross[i % 3][j % 3]
        for j in range(N)) for i in range(N))


def baseline():
    return tuple(tuple(
        Q(0) if i == j else
        (Q(9, 20) if i // 3 == j // 3 else Q(1, 30))
        for j in range(N)) for i in range(N))


def check_matrix(p):
    assert len(p) == N and all(len(row) == N for row in p)
    assert all(sum(row) == 1 for row in p)
    assert all(p[i][i] == 0 for i in range(N))
    assert all(p[i][j] == p[j][i] and p[i][j] >= 0
               for i in range(N) for j in range(N))
    assert sum(p[i][j] for i in range(N) for j in range(i + 1, N)) == 3
    assert sum(p[i][j] for i in range(3) for j in range(3, N)) == Q(3, 10)


def matvec(p, v):
    return tuple(sum(p[i][j] * v[j] for j in range(N)) for i in range(N))


def same_group(p, lag):
    v = SIGNS
    for _ in range(lag):
        v = matvec(p, v)
    c = sum(x * y for x, y in zip(SIGNS, v)) / N
    return (1 + c) / 2


def uninterrupted_group_survival(p, lag):
    """Probability of remaining in starting group at EVERY step through lag.

    Initial distribution is uniform on the first of the two 3-position groups.
    Later return trajectories are excluded by restricting to the intra block.
    """
    v = (Q(1, 3), Q(1, 3), Q(1, 3))
    for _ in range(lag):
        v = tuple(sum(v[i] * p[i][j] for i in range(3)) for j in range(3))
    return sum(v)


def crossing_rates(p):
    return tuple(sum(p[i][j] for j in range(N)
                     if SIGNS[i] != SIGNS[j]) for i in range(N))


def moment2_formula(p):
    rates = crossing_rates(p)
    mean = sum(rates) / N
    var = sum((r - mean)**2 for r in rates) / N
    return 1 - 2*mean + 2*mean**2 + 2*var, var


def third_gap_formula():
    """Increase C over B on lag 3 from cross-edge redistribution."""
    v = tuple(1 - 2*r for r in R)
    h = ((0, 1, Q(1, 100)), (0, 2, Q(1, 100)),
         (1, 2, Q(2, 100)))
    return sum(weight * (v[i] - v[j])**2 for i, j, weight in h) / 6


def main():
    a, b, c = baseline(), model(cross_diagonal()), model(cross_rearranged())
    for p in (a, b, c):
        check_matrix(p)
        formula, var = moment2_formula(p)
        assert same_group(p, 2) == formula
        print(f"variance={var} p2={formula}")
    assert crossing_rates(b) == crossing_rates(c)
    assert same_group(a, 1) == same_group(b, 1) == same_group(c, 1)
    assert same_group(b, 2) == same_group(c, 2)
    gap = same_group(c, 3) - same_group(b, 3)
    assert gap == third_gap_formula() == Q(14, 46875)
    assert gap > 0
    # Same within-group transition block implies identical survival for ALL lags,
    # not just for the finite set tested below.
    for lag in range(26):
        assert uninterrupted_group_survival(b, lag) == uninterrupted_group_survival(c, lag)
    assert uninterrupted_group_survival(b, 5) == Q(37467597, 62500000)
    assert same_group(b, 5) > uninterrupted_group_survival(b, 5)
    print("k    homogeneous       diagonal           redistributed")
    for lag in (1, 2, 3, 5, 10):
        print(f"{lag:2d}   " + "  ".join(
            f"{float(same_group(p, lag)):.12%}" for p in (a, b, c)))
    print("k  uninterrupted survival B = C; distinguish RETURN from SURVIVAL")
    for lag in (1, 2, 3, 5, 10):
        print(lag, f"{float(uninterrupted_group_survival(b, lag)):.12%}")
    print("k=3 gap C-B fraction:", gap,
          "percentage points:", float(gap) * 100)
    print("CHECKS PASSED: first two coarse responses B/C match; third differs.")
    print("All micro rules remain fixed; no learning process was modeled.")


if __name__ == "__main__":
    main()
