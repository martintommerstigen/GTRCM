#!/usr/bin/env python3
"""Exact rational check of sequential clock-comparison backreaction.

Author: Inger Lise (this ChatGPT conversation, 2026-10-26).
Status: REP/DER/DEM/NEG; not emergent clocks or new fundamental physics.
Only Python standard library. Usage: python3 clock_cycle_feedback.py
"""
from fractions import Fraction as Q
from functools import reduce
from operator import mul
from random import Random

def product(xs):
    return reduce(mul, xs, Q(1))

def sequential_cycle(path, initial_weights, effects):
    """Each oriented edge reads the current target/source ratio; then acts."""
    assert len(path) >= 4 and path[0] == path[-1]
    assert all(x > 0 for x in initial_weights)
    w = list(initial_weights)
    reports, changes = [], []
    for a, b in zip(path, path[1:]):
        reports.append(w[b] / w[a])
        intervention = effects[frozenset((a, b))]
        changes.append(intervention)
        for idx, factor in intervention.items():
            assert factor > 0
            w[idx] *= factor
    predicted = product(
        changes[j].get(path[0], Q(1)) /
        changes[j].get(path[j+1], Q(1))
        for j in range(len(changes)-1)
    )
    observed = product(reports)
    assert observed == predicted
    return reports, observed, tuple(w)

def examples():
    w = (Q(1), Q(2), Q(6))
    effects = {
        frozenset((0, 1)): {2: Q(5, 4)},
        frozenset((1, 2)): {0: Q(4, 3)},
        frozenset((2, 0)): {},
    }
    forward = sequential_cycle((0, 1, 2, 0), w, effects)
    backward = sequential_cycle((0, 2, 1, 0), w, effects)
    assert forward[0] == [Q(2), Q(15,4), Q(8,45)]
    assert backward[0] == [Q(6), Q(1,3), Q(2,3)]
    assert forward[1] == backward[1] == Q(4, 3)
    only_first = dict(effects)
    only_first[frozenset((1, 2))] = {}
    hidden = sequential_cycle((0, 1, 2, 0), w, only_first)
    assert hidden[0] == [Q(2), Q(15,4), Q(2,15)]
    assert hidden[1] == Q(1)
    print("forward:", forward[0], "cycle product:", forward[1])
    print("reverse:", backward[0], "cycle product:", backward[1])
    print("nontrivial first backreaction but zero holonomy:", hidden[1])

def randomized_exact_tests():
    rng = Random(20261026)
    count = 0
    for n in range(3, 9):
        path = tuple(range(n)) + (0,)
        for _ in range(300):
            weights = [
                Q(rng.randrange(1, 10), rng.randrange(1, 10))
                for i in range(n)
            ]
            changes = [
                {i: Q(rng.randrange(1,8),rng.randrange(1,8))
                 for i in range(n) if rng.random() < 0.3}
                for step in range(n)
            ]
            w = weights[:]
            reports = []
            for step, (a,b) in enumerate(zip(path,path[1:])):
                reports.append(w[b]/w[a])
                for i,v in changes[step].items():
                    w[i] *= v
            predicted = product(
                changes[j].get(0, Q(1)) /
                changes[j].get(j+1, Q(1))
                for j in range(n-1)
            )
            assert product(reports) == predicted
            count += 1
    assert count == 1800
    print(f"PASS: {count} additional rational cycle identities")

if __name__ == "__main__":
    examples()
    randomized_exact_tests()
