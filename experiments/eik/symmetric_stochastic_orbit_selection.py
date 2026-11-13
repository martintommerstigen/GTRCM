#!/usr/bin/env python3
"""Eik R6 — symmetry constrains stochastic actualization on a transitive orbit.

If a present state is fixed by a symmetry group and the possible next
outcomes form one transitive orbit, an equivariant normalized probability
kernel supported only on that orbit must be uniform.

Two-outcome swap orbit -> 1/2, 1/2.
Three-outcome cyclic orbit -> 1/3, 1/3, 1/3.

This is elementary finite-group probability, not a derivation of probability
itself, Born's rule, quantum mechanics, or the physically correct outcome set.

Status: REP / DER / DEM / OPEN.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import product
import json


def solve_swap_orbit() -> dict:
    # Symmetry swaps a<->b and fixes the preparation s.
    # Equivariance at s requires P(a|s)=P(b|s).
    candidates = []
    for numerator in range(0, 13):
        p = F(numerator, 12)
        q = 1 - p
        if p == q:
            candidates.append((p, q))

    assert candidates == [(F(1, 2), F(1, 2))]
    return {
        "orbit_size": 2,
        "solution": [str(x) for x in candidates[0]],
    }


def solve_cyclic_orbit() -> dict:
    # C3 acts transitively on a,b,c and fixes the preparation.
    # Invariance requires p_a=p_b=p_c and normalization sum=1.
    solutions = []
    denominator = 12
    for na, nb, nc in product(range(denominator + 1), repeat=3):
        pa, pb, pc = F(na, denominator), F(nb, denominator), F(nc, denominator)
        if pa + pb + pc == 1 and pa == pb == pc:
            solutions.append((pa, pb, pc))

    assert solutions == [(F(1, 3), F(1, 3), F(1, 3))]
    return {
        "orbit_size": 3,
        "solution": [str(x) for x in solutions[0]],
    }


def general_orbit_argument(max_n: int = 12) -> dict[str, str]:
    # For a transitive finite orbit O of size n, group invariance makes all
    # point probabilities equal to q; normalization gives n*q=1.
    result = {}
    for n in range(1, max_n + 1):
        q = F(1, n)
        assert sum((q for _ in range(n)), F(0)) == 1
        result[str(n)] = str(q)
    return result


def verify() -> dict:
    swap = solve_swap_orbit()
    cyclic = solve_cyclic_orbit()
    general = general_orbit_argument()

    result = {
        "status": "PASS",
        "swap_orbit": swap,
        "cyclic_orbit": cyclic,
        "transitive_orbit_uniform_weight_1_over_n": general,
        "claim": (
            "Given a symmetry-fixed preparation, a normalized stochastic "
            "actualization kernel, support restricted to one finite transitive "
            "symmetry orbit, and equivariance of that kernel, the distribution "
            "on that orbit is forced to be uniform."
        ),
        "not_claimed": [
            "why stochastic actualization exists",
            "why exactly one orbit is physically possible",
            "Born rule for unequal amplitudes",
            "quantum mechanics",
            "unique GTRCM microevent law",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
