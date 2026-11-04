#!/usr/bin/env python3
r"""Eik R45 — consistent dynamics without a finest finite scale.

Known mathematical representation
---------------------------------
For level n let
    X_n = Z / 2^n Z
with dynamics
    F_n(x) = x + 1 mod 2^n
and projection from level n+1 to n
    p_n(x) = x mod 2^n.

Then
    p_n o F_{n+1} = F_n o p_n.

Thus every finite scale has exact closed dynamics and every finer scale projects
consistently to the coarser one. The family can be extended to arbitrary n; no
finite level is selected as "the final microscopic level".

The inverse limit of this standard system is the 2-adic integers. We use that
only as known mathematics/REP, not as a claim that nature is 2-adic.

Important scale aliasing
------------------------
After 2^n steps:
- level n returns exactly to its starting state;
- level n+1 generally has NOT returned: it differs by 2^n.

So exact recurrence at a coarse scale does not imply recurrence of a finer
description.

Status: known projective-limit mathematics / exact DER / DEM / OPEN.
"""

import json

MAX_N = 10


def size(n):
    return 1 << n


def F(n, x):
    return (x + 1) % size(n)


def project(n, x_from_n_plus_1):
    return x_from_n_plus_1 % size(n)


def iterate(n, x, steps):
    return (x + steps) % size(n)


def verify():
    commuting_checks = 0
    for n in range(1, MAX_N):
        for x in range(size(n + 1)):
            lhs = project(n, F(n + 1, x))
            rhs = F(n, project(n, x))
            assert lhs == rhs
            commuting_checks += 1

    recurrence_witnesses = []
    for n in range(1, MAX_N):
        steps = size(n)
        for x in range(size(n + 1)):
            coarse_start = project(n, x)
            coarse_end = iterate(n, coarse_start, steps)
            fine_end = iterate(n + 1, x, steps)

            assert coarse_end == coarse_start
            # At level n+1, adding 2^n flips the high residue class and cannot
            # return modulo 2^(n+1).
            assert fine_end != x

        recurrence_witnesses.append({
            "coarse_level": n,
            "coarse_period": steps,
            "finer_level": n + 1,
            "finer_returned_after_coarse_period": False,
        })

    # A compatible family of residues can always be extended one level further
    # in at least two ways. No finite prefix forces a final finest state.
    extension_counts = []
    for n in range(1, MAX_N):
        counts = []
        for x in range(size(n)):
            extensions = [
                y for y in range(size(n + 1))
                if project(n, y) == x
            ]
            assert len(extensions) == 2
            counts.append(len(extensions))
        extension_counts.append({
            "level": n,
            "extensions_per_state_to_next_level": sorted(set(counts)),
        })

    result = {
        "status": "PASS",
        "levels_checked": list(range(1, MAX_N + 1)),
        "commuting_projection_checks": commuting_checks,
        "all_adjacent_scale_diagrams_commute": True,
        "coarse_recurrence_not_fine_recurrence": recurrence_witnesses,
        "finite_state_has_two_next_scale_extensions": extension_counts,
        "claim": (
            "A hierarchy of exact predictive closures can remain dynamically "
            "consistent across arbitrarily many refinements without selecting a "
            "final finite micro-level. Coarse recurrence can coexist with hidden "
            "finer change."
        ),
        "gtrcm_consequence": (
            "GTRCM does not logically need a smallest thing merely to make "
            "cross-scale dynamics coherent. 'Micro' can remain scale-indexed. "
            "If nature has a terminal scale, that requires empirical/generative "
            "evidence beyond the demand for mathematical consistency."
        ),
        "not_claimed": [
            "physical reality is the 2-adic integers",
            "nature has infinitely many scales",
            "Planck scale is unreal",
            "all GTRCM closures form a projective system",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
