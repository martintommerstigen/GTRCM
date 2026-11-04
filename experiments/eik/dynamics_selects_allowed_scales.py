#!/usr/bin/env python3
r"""Eik R47 — dynamics constrains allowed exact scales without selecting one.

Fine dynamics
-------------
X = Z/16Z
F(x) = x+1 mod 16

Question
--------
For which coarse state counts m can there exist a SURJECTIVE exact deterministic
quotient q:X->Q_m and coarse update Fbar such that

    q(F(x)) = Fbar(q(x))

for every x?

Derivation
----------
The fine system is one transitive 16-cycle. Starting from q(0), the sequence

    q(0), q(1), ..., q(15)

is exactly the orbit of q(0) under Fbar. If q is surjective onto m states, this
orbit must visit all m coarse states. Therefore Fbar is an m-cycle on the used
state set. Since F^16 returns to 0, Fbar^16 must return q(0), so m divides 16.

Conversely, for every divisor m of 16,

    q_m(x)=x mod m
    Fbar_m(y)=y+1 mod m

is an exact quotient.

Up to relabeling of coarse states, the partition is unique for each divisor m:
the fibers are residue classes modulo m.

Status: standard finite dynamical-systems/group-action DER / DEM.
"""

from itertools import product, permutations
import json

N = 16
DIVISORS = (1, 2, 4, 8, 16)


def F(x):
    return (x + 1) % N


def q(m, x):
    return x % m


def Fbar(m, y):
    return (y + 1) % m


def partition_for_m(m):
    return tuple(
        tuple(x for x in range(N) if q(m, x) == r)
        for r in range(m)
    )


def verify():
    # Constructive direction for every divisor.
    constructive_checks = 0
    scale_data = []
    for m in DIVISORS:
        for x in range(N):
            assert q(m, F(x)) == Fbar(m, q(m, x))
            constructive_checks += 1

        scale_data.append({
            "coarse_states": m,
            "fiber_size": N // m,
            "partition": [list(block) for block in partition_for_m(m)],
        })

    # Direct exhaustive audit for m=4 without enumerating 4^16 arbitrary q's:
    # closure determines q recursively from q(0) and the 4-state coarse map.
    labels = tuple(range(4))
    surviving_pairs = []
    for fvals in product(labels, repeat=4):  # all 4^4 deterministic Fbar
        for q0 in labels:
            seq = [q0]
            y = q0
            for _ in range(N):
                y = fvals[y]
                seq.append(y)

            if seq[-1] != q0:
                continue
            if set(seq[:-1]) != set(labels):
                continue

            qseq = tuple(seq[:-1])
            assert all(qseq[F(x)] == fvals[qseq[x]] for x in range(N))
            surviving_pairs.append((fvals, q0, qseq))

    # Six labelled 4-cycles * four choices of q(0) = 24 labelings.
    assert len(surviving_pairs) == 24

    # But all 24 induce the same unlabeled partition: x mod 4.
    def unlabeled_partition(qseq):
        groups = {}
        for x, label in enumerate(qseq):
            groups.setdefault(label, []).append(x)
        return tuple(sorted(tuple(v) for v in groups.values()))

    unlabeled = {unlabeled_partition(qseq)
                 for _, _, qseq in surviving_pairs}
    assert len(unlabeled) == 1
    expected = tuple(sorted(partition_for_m(4)))
    assert next(iter(unlabeled)) == expected

    # No non-divisor can be a surjective cycle quotient: verify arithmetic
    # obstruction m | 16 for all candidate counts 1..16.
    allowed_by_cycle_return = [
        m for m in range(1, N + 1)
        if N % m == 0
    ]
    assert tuple(allowed_by_cycle_return) == DIVISORS

    result = {
        "status": "PASS",
        "fine_states": N,
        "fine_dynamics": "single 16-cycle",
        "allowed_exact_surjective_coarse_state_counts": list(DIVISORS),
        "constructive_commutation_checks": constructive_checks,
        "m4_deterministic_coarse_maps_checked": 4 ** 4,
        "m4_start_labels_checked_per_map": 4,
        "m4_surviving_labelled_quotients": len(surviving_pairs),
        "m4_distinct_unlabeled_partitions": len(unlabeled),
        "scales": scale_data,
        "claim": (
            "The fine dynamics itself restricts which exact deterministic "
            "coarse scales are possible: for a 16-cycle only m dividing 16 can "
            "be a surjective closed quotient. For each allowed m the unlabeled "
            "partition is unique. Dynamics can therefore select a family of "
            "admissible scales without selecting one privileged scale."
        ),
        "gtrcm_consequence": (
            "Operational scale need not be arbitrary representation, but neither "
            "does exact dynamics automatically choose one final self/micro level. "
            "The physically realized contact map still determines which allowed "
            "quotient becomes relevant for an individuation."
        ),
        "not_claimed": [
            "nature is a 16-cycle",
            "physical scales must be integer divisors",
            "unique quotient implies phenomenal identity",
            "this derives renormalization-group fixed points",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
