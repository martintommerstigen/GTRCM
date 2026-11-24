#!/usr/bin/env python3
"""R47: a chosen contact can inflate apparent full automorphism group.

Historical basis: Riss R7c's corrected D4 source pair and R7b instrument alias.
Exact permutation enumeration; conditional model, not natural physics.
"""
from fractions import Fraction as F
from itertools import permutations


def gen(a, b):
    return tuple(tuple(-2*a-b if i == j else b if (j-i) % 4 == 2 else a
                       for j in range(4)) for i in range(4))


def aut_count(q):
    return sum(all(q[p[i]][p[j]] == q[i][j]
                   for i in range(4) for j in range(4))
               for p in permutations(range(4)))


def run():
    a = gen(F(1,2), F(2))
    b = gen(F(3,4), F(3,2))
    baseline = gen(F(1), F(1))
    other_setting = gen(F(2), F(3,2))
    checks = 0
    for q in (a, b):
        assert aut_count(q) == 8; checks += 1
    assert aut_count(baseline) == 24; checks += 1
    assert aut_count(other_setting) == 8; checks += 1
    assert a != b != baseline; checks += 1
    print(f"R47 symmetry: {checks}/{checks} PASS; source D4 -> contacted S4 -> setting-dependent D4")


if __name__ == '__main__':
    run()
