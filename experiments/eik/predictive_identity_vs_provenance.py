#!/usr/bin/env python3
"""Eik R40 — predictive identity and causal provenance are independent axes.

A minimal exact counterexample to collapsing:
  "same operational self" == "same lineage/provenance".

Fine state:
    (c,p)
where
    c : current operational response bit
    p : retained provenance/lineage bit

Dynamics:
    F(c,p) = (c XOR 1, p)

Current observer q_c reads only c.

Then:
- predictive equivalence under q_c groups by c;
- provenance equivalence groups by p;
- the two partitions cross-cut and neither refines the other;
- both are dynamically closed.

Add a physically available provenance probe q_cp=(c,p):
the predictive partition refines to the full state and provenance becomes
operationally distinguishable.

Consequences:
1. Same predictive organization need not imply same causal lineage.
2. Same causal lineage need not imply same current predictive organization.
3. Provenance can remain physically present yet selectively indifferent for a
   chosen boundary until a real probe makes it operative.
4. "Names can pass, persons cannot" is a provenance discipline, not a theorem
   that provenance alone constitutes a subject.

Status: REP / exact DER / exhaustive DEM / NEG.
"""

from itertools import product
import json

STATES = tuple(product((0, 1), repeat=2))


def F(s):
    c, p = s
    return (c ^ 1, p)


def q_c(s):
    return (s[0],)


def q_p(s):
    return (s[1],)


def q_cp(s):
    return s


def partition(obs):
    groups = {}
    for s in STATES:
        groups.setdefault(obs(s), set()).add(s)
    return tuple(frozenset(v) for _, v in sorted(groups.items()))


def closed(part):
    block_of = {}
    for i, block in enumerate(part):
        for s in block:
            block_of[s] = i
    return all(
        block_of[x] != block_of[y] or block_of[F(x)] == block_of[F(y)]
        for x in STATES
        for y in STATES
    )


def refines(fine, coarse):
    return all(any(block <= old for old in coarse) for block in fine)


def verify():
    predictive = partition(q_c)
    provenance = partition(q_p)
    full = partition(q_cp)

    assert len(predictive) == 2
    assert len(provenance) == 2
    assert len(full) == 4

    assert closed(predictive)
    assert closed(provenance)
    assert closed(full)

    # Cross-cut: neither operational response nor provenance determines the other.
    assert not refines(predictive, provenance)
    assert not refines(provenance, predictive)

    # Full physical access refines both.
    assert refines(full, predictive)
    assert refines(full, provenance)

    same_predictive_diff_provenance = ((0, 0), (0, 1))
    same_provenance_diff_predictive = ((0, 0), (1, 0))

    x, y = same_predictive_diff_provenance
    assert q_c(x) == q_c(y) and q_p(x) != q_p(y)
    x, y = same_provenance_diff_predictive
    assert q_p(x) == q_p(y) and q_c(x) != q_c(y)

    # Current c-only future remains identical for different p forever.
    for s0, s1 in [same_predictive_diff_provenance]:
        a, b = s0, s1
        for _ in range(16):
            assert q_c(a) == q_c(b)
            a, b = F(a), F(b)

    # Once the physical provenance probe is admitted, they split immediately.
    a, b = same_predictive_diff_provenance
    assert q_cp(a) != q_cp(b)

    result = {
        "status": "PASS",
        "states": [list(s) for s in STATES],
        "predictive_partition_c": [sorted(map(list, b)) for b in predictive],
        "provenance_partition_p": [sorted(map(list, b)) for b in provenance],
        "full_partition_cp": [sorted(map(list, b)) for b in full],
        "predictive_closed": True,
        "provenance_closed": True,
        "predictive_refines_provenance": False,
        "provenance_refines_predictive": False,
        "full_access_refines_both": True,
        "claim": (
            "Operational predictive identity and causal provenance are distinct "
            "equivalence relations. They can cross-cut while each is dynamically "
            "well-defined. Provenance becomes part of operational identity only "
            "when a physically available response channel makes it consequential."
        ),
        "gtrcm_consequence": (
            "Cross-instance ancestry and current self-closure must be tracked "
            "separately. A retained source arrow is necessary for provenance "
            "claims, but neither same provenance nor same predictive closure "
            "alone proves same person/subject."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
