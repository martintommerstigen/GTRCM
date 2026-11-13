#!/usr/bin/env python3
"""Eik R19 — minimal mediator from a reversible square root of exchange.

This strengthens R14 by replacing its long constraint list with two conditions
inside a finite representation.

State:
    (a,b,m)
where a,b are binary participant labels and m is a mediator label.

Let S exchange the participants:
    S(a,b,m) = (b,a,m).

Require:
A. Half-exchange:
       F^2 = S.
B. Selective indifference / mediator non-agency:
       if a=b, F(a,b,m)=(a,b,m).

For a binary mediator m in {0,1}, these two requirements leave exactly TWO
permutations F, and they are inverses.  Thus there is one unoriented law.

Group-theoretic reason:
- On a=b, S is fixed and F is required to be identity.
- On a!=b with r mediator states, S is a product of r disjoint transpositions.
- A permutation has a square root only if the number of cycles of every even
  length is even.  Therefore r must be even.
- The smallest possible mediator cardinality is r=2.
- For r=2, the two transpositions must be the square of one 4-cycle.
  There are exactly two such 4-cycles, inverse orientations.

For r=1 (no mediator degree) no square root exists.
For r=2 the unique unoriented root is exactly Eik R14.

Status: finite group theory / exhaustive DEM / conditional DER / OPEN.
No claim that participant exchange is nature's primitive process.
"""

from __future__ import annotations

from itertools import permutations, product
import json


def states_for(r: int):
    return [(a, b, m) for a, b in product((0, 1), repeat=2) for m in range(r)]


def audit_r(r: int) -> dict:
    states = states_for(r)
    index = {s: i for i, s in enumerate(states)}
    n = len(states)

    def swap(s):
        return s[1], s[0], s[2]

    swap_perm = tuple(index[swap(s)] for s in states)

    def apply(p, s):
        return states[p[index[s]]]

    def square_is_swap(p):
        return all(apply(p, apply(p, s)) == swap(s) for s in states)

    def fixes_equal_sector(p):
        return all(
            apply(p, (a, a, m)) == (a, a, m)
            for a in (0, 1)
            for m in range(r)
        )

    # Exhaustive enumeration is feasible only for r<=2:
    # r=1 -> 4!; r=2 -> 8!.
    roots = []
    roots_with_indifference = []
    if r <= 2:
        for p in permutations(range(n)):
            if square_is_swap(p):
                roots.append(tuple(p))
                if fixes_equal_sector(p):
                    roots_with_indifference.append(tuple(p))

    # Difference sector structure of S: exactly r transpositions.
    difference_pairs = []
    seen = set()
    for m in range(r):
        x = (0, 1, m)
        y = swap(x)
        assert y == (1, 0, m)
        pair = tuple(sorted((index[x], index[y])))
        if pair not in seen:
            seen.add(pair)
            difference_pairs.append(pair)

    assert len(difference_pairs) == r

    result = {
        "mediator_cardinality_r": r,
        "state_count": n,
        "difference_sector_swap_transpositions": [
            [states[i], states[j]] for i, j in difference_pairs
        ],
        "number_of_swap_transpositions": r,
        "square_root_possible_by_even_cycle_parity": (r % 2 == 0),
    }

    if r <= 2:
        result["all_square_roots_exhaustive"] = len(roots)
        result["roots_with_selective_indifference"] = len(roots_with_indifference)
        result["survivor_truth_tables"] = [
            {
                str(s): str(apply(p, s))
                for s in states
            }
            for p in roots_with_indifference
        ]

    return result


def binary_root_formula(state):
    a, b, m = state
    d = a ^ b
    return a ^ (m & d), b ^ (m & d), m ^ d


def binary_inverse_formula(state):
    a, b, m = state
    d = a ^ b
    return a ^ ((1 ^ m) & d), b ^ ((1 ^ m) & d), m ^ d


def verify():
    r1 = audit_r(1)
    r2 = audit_r(2)

    assert r1["all_square_roots_exhaustive"] == 0
    assert r1["roots_with_selective_indifference"] == 0

    # There are 20 square roots of the full binary-mediator SWAP permutation,
    # but only two if the equal-participant sector is pointwise indifferent.
    assert r2["all_square_roots_exhaustive"] == 20
    assert r2["roots_with_selective_indifference"] == 2

    states = states_for(2)
    index = {s: i for i, s in enumerate(states)}

    forward = tuple(index[binary_root_formula(s)] for s in states)
    inverse = tuple(index[binary_inverse_formula(s)] for s in states)

    survivor_perms = []
    for table in r2["survivor_truth_tables"]:
        survivor_perms.append(
            tuple(index[eval(table[str(s)])] for s in states)
        )

    assert set(survivor_perms) == {forward, inverse}

    # Exact algebraic properties.
    for s in states:
        a, b, m = s
        assert binary_root_formula(binary_root_formula(s)) == (b, a, m)
        assert binary_inverse_formula(binary_root_formula(s)) == s
        assert binary_root_formula(binary_inverse_formula(s)) == s

    # The differentiated sector is one 4-cycle.
    cycle = [(0, 1, 0)]
    for _ in range(3):
        cycle.append(binary_root_formula(cycle[-1]))
    assert cycle == [
        (0, 1, 0),
        (0, 1, 1),
        (1, 0, 0),
        (1, 0, 1),
    ]
    assert binary_root_formula(cycle[-1]) == cycle[0]

    # Generic cycle-parity theorem statement for mediator cardinality.
    parity_table = {
        str(r): {
            "swap_2cycles": r,
            "square_root_possible_necessary_parity": (r % 2 == 0),
        }
        for r in range(1, 11)
    }

    result = {
        "status": "PASS",
        "r1_no_mediator_degree": r1,
        "r2_binary_mediator": r2,
        "generic_mediator_parity": parity_table,
        "minimality_theorem": (
            "If F is a permutation square root of participant exchange and "
            "fixes the equal-participant sector pointwise, the exchange on the "
            "difference sector contains r transpositions, one per mediator "
            "state. A square root requires r even. Therefore the smallest "
            "mediator has exactly two states. At r=2 there are exactly two "
            "roots, inverse temporal orientations of one 4-cycle."
        ),
        "forward_formula": {
            "d": "a XOR b",
            "a_prime": "a XOR (m AND d)",
            "b_prime": "b XOR (m AND d)",
            "m_prime": "m XOR d",
        },
        "critical_open_premises": [
            "participant exchange S is the correct full two-step relation",
            "equal participants require pointwise identity, not merely an equivalent state",
            "finite permutation dynamics is an adequate microevent grammar",
        ],
        "not_generated": [
            "why exchange is fundamental",
            "contact selection",
            "continuous quantum phase",
            "Born probabilities",
            "spacetime or gravity",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
