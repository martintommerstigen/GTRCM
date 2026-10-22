#!/usr/bin/env python3
"""Exact six-state permutation witnessing reversible macro-synchronization.
Only a finite mathematical example; not a physical reversibility claim.
"""
from itertools import product

X = ("A", "B", "S")
E = (0, 1)
states = list(product(X, E))
F = {state: state for state in states}

# Disjoint swaps: a bijection on all six full states.
for left, right in (
    (("A", 0), ("S", 0)),
    (("B", 0), ("S", 1)),
):
    F[left], F[right] = right, left

assert len(F) == 6
assert len(set(F.values())) == 6
assert all(F[F[state]] == state for state in states)
assert F[("A", 0)] == ("S", 0)
assert F[("B", 0)] == ("S", 1)

if __name__ == "__main__":
    print("full_states:", len(states))
    print("injective_and_bijective:", True)
    print("A ->", F[("A", 0)])
    print("B ->", F[("B", 0)])
