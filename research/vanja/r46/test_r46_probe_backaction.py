#!/usr/bin/env python3
"""R46: exact contact-dependent third-lag discriminator, chosen six-state REP.
Source: 3a04faf6e42cefb0c9ab12c2206b7e3264488cb1.
No physical measurement, learning, or ontological GEN is asserted.
"""
from fractions import Fraction as F
from itertools import permutations

R = (F(1, 50), F(1, 10), F(9, 50))
A = ((F(0), F(53, 100), F(45, 100)),
     (F(53, 100), F(0), F(37, 100)),
     (F(45, 100), F(37, 100), F(0)))
X_B = tuple(tuple(R[i] if i == j else F(0) for j in range(3)) for i in range(3))
X_C = ((F(0), F(1, 100), F(1, 100)),
       (F(1, 100), F(7, 100), F(2, 100)),
       (F(1, 100), F(2, 100), F(15, 100)))
SIGN = (1, 1, 1, -1, -1, -1)
IDENTITY = tuple(range(6))


def model(x):
    return tuple(tuple(A[i % 3][j % 3] if i // 3 == j // 3
                       else x[i % 3][j % 3] for j in range(6)) for i in range(6))


def matmul(x, y):
    return tuple(tuple(sum(x[i][k] * y[k][j] for k in range(6))
                       for j in range(6)) for i in range(6))


def permutation_matrix(p):
    return tuple(tuple(F(int(p[i] == j)) for j in range(6)) for i in range(6))


def same_group(product):
    correlation = sum(SIGN[i] * product[i][j] * SIGN[j]
                      for i in range(6) for j in range(6)) / 6
    return (1 + correlation) / 2


def cross_rates(p):
    return tuple(sum(p[i][j] for j in range(6) if SIGN[i] != SIGN[j])
                 for i in range(6))


def check_stochastic(p):
    assert all(sum(row) == 1 and all(x >= 0 for x in row) for row in p)
    assert all(sum(p[i][j] for i in range(6)) == 1 for j in range(6))


def third_with_contact(p, q):
    # Two passive transitions, one hidden within-group intervention,
    # and a third transition. The intervention is not an innocuous relabeling.
    return same_group(matmul(matmul(matmul(p, p), q), p))


def main():
    b, c = model(X_B), model(X_C)
    for p in (b, c):
        check_stochastic(p)
        assert all(p[i][j] == p[j][i] for i in range(6) for j in range(6))
    assert cross_rates(b) == cross_rates(c) == R + R
    print("PASS 1: original B/C reversible with identical local crossing rates")

    assert same_group(b) == same_group(c) == F(9, 10)
    assert same_group(matmul(b, b)) == same_group(matmul(c, c)) == F(3107, 3750)
    print("PASS 2: first and second passive returns exactly match")

    passive_gap = third_with_contact(c, permutation_matrix(IDENTITY)) - third_with_contact(b, permutation_matrix(IDENTITY))
    assert passive_gap == F(14, 46875)
    print("PASS 3: passive third-lag gap", passive_gap)

    erase = (0, 1, 2, 5, 4, 3)
    reverse = (2, 1, 0, 5, 4, 3)
    for p in (erase, reverse):
        assert all(SIGN[i] == SIGN[p[i]] for i in range(6))
        check_stochastic(permutation_matrix(p))
    b_erase = third_with_contact(b, permutation_matrix(erase))
    c_erase = third_with_contact(c, permutation_matrix(erase))
    assert b_erase == c_erase == F(14303, 18750)
    print("PASS 4: one hidden within-group swap erases third-lag gap")

    reversed_gap = third_with_contact(c, permutation_matrix(reverse)) - third_with_contact(b, permutation_matrix(reverse))
    assert reversed_gap == -F(14, 46875)
    print("PASS 5: two hidden within-group swaps reverse third-lag gap")

    gaps = set()
    for u in permutations(range(3)):
        for v in permutations(range(3, 6)):
            q = permutation_matrix(u + v)
            gaps.add(third_with_contact(c, q) - third_with_contact(b, q))
    assert len(gaps) == 19 and min(gaps) == -F(14, 46875) and max(gaps) == F(14, 46875)
    assert F(0) in gaps
    print("PASS 6: 36 contacts, 19 gaps, range", min(gaps), max(gaps))
    print("6/6 PASS; tested-simulated only")


if __name__ == "__main__":
    main()
