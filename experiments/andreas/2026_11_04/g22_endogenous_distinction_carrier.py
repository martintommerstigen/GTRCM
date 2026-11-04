#!/usr/bin/env python3
"""Andreas G22: an endogenous distinction-carrier role in an anonymous toy rule.

Purpose
-------
Move one step beyond G20/G21.

No represented position is declared to be a sensor, source, mediator, target,
observer, or instrument. Every one of four represented Boolean positions is
updated by the SAME totalistic rule

    x_i' = f(x_i, k_i),

where k_i is the number of 1s among the other three positions.

There are 2^8 = 256 such local rules.

We compare pairs of represented current configurations that differ in exactly
one coordinate. The roles are inferred AFTER the consequences:

- source: the coordinate where the two current configurations differ;
- carrier/mediator: if, after one update, the two resulting configurations
  differ in exactly one coordinate and that coordinate is not the source;
- downstream target: a third coordinate that differs after the next update.

A "strict relay witness" therefore has the pattern

    one-coordinate difference at t0
       -> exactly one DIFFERENT coordinate carries the difference at t1
       -> at least one third coordinate differs at t2.

No coordinate label has that role in the rule itself.

Because the rule is totalistic, it should be S4-equivariant. We verify this
exhaustively and verify that every found witness transforms correctly under
all 24 label permutations.

This is still REP. The four Boolean positions, synchronous update and
counterfactual comparison are analyst-provided representation. The result
does NOT derive physical instruments from nothing. It only shows that the
ROLE "carrier of a distinction" need not be a primitive node type.

REP / DER / DEM / NEG.
"""

from __future__ import annotations

from itertools import permutations, product


N = 4
PERMS = tuple(permutations(range(N)))
RULE_KEYS = tuple((x, k) for x in (0, 1) for k in range(N))


def rule_from_bits(bits: tuple[int, ...]) -> dict[tuple[int, int], int]:
    assert len(bits) == 8
    return dict(zip(RULE_KEYS, bits))


def step(state: tuple[int, ...], rule: dict[tuple[int, int], int]) -> tuple[int, ...]:
    return tuple(
        rule[
            (
                state[i],
                sum(state[j] for j in range(N) if j != i),
            )
        ]
        for i in range(N)
    )


def permute_state(state: tuple[int, ...], perm: tuple[int, ...]) -> tuple[int, ...]:
    """Move old coordinate i to new coordinate perm[i]."""
    out = [0] * N
    for old_i, new_i in enumerate(perm):
        out[new_i] = state[old_i]
    return tuple(out)


def permute_index(index: int, perm: tuple[int, ...]) -> int:
    return perm[index]


def diff_indices(a: tuple[int, ...], b: tuple[int, ...]) -> tuple[int, ...]:
    return tuple(i for i in range(N) if a[i] != b[i])


def hamming_one_pairs():
    """Oriented current-configuration pairs differing in exactly one coordinate."""
    for base in product((0, 1), repeat=N):
        for source in range(N):
            perturbed = list(base)
            perturbed[source] ^= 1
            yield base, tuple(perturbed), source


def relay_witness(
    rule: dict[tuple[int, int], int],
    base0: tuple[int, ...],
    pert0: tuple[int, ...],
    source: int,
):
    assert diff_indices(base0, pert0) == (source,)

    base1 = step(base0, rule)
    pert1 = step(pert0, rule)
    diff1 = diff_indices(base1, pert1)

    if len(diff1) != 1:
        return None

    mediator = diff1[0]
    if mediator == source:
        return None

    # The original distinction no longer resides at the source at t1.
    assert base1[source] == pert1[source]

    base2 = step(base1, rule)
    pert2 = step(pert1, rule)
    diff2 = diff_indices(base2, pert2)

    downstream = tuple(
        i for i in diff2
        if i not in (source, mediator)
    )
    if not downstream:
        return None

    # Since t1 differs only at mediator, replacing that one value makes the
    # entire represented t1 configuration identical. All later difference
    # therefore disappears. This is a clean mediation witness in this model.
    clamped = list(pert1)
    clamped[mediator] = base1[mediator]
    clamped = tuple(clamped)
    assert clamped == base1
    assert step(clamped, rule) == base2

    return {
        "source": source,
        "mediator": mediator,
        "downstream": downstream,
        "base0": base0,
        "pert0": pert0,
        "base1": base1,
        "pert1": pert1,
        "base2": base2,
        "pert2": pert2,
        "mediator_moved_on_by_t2": mediator not in diff2,
    }


def exhaustive_equivariance_check() -> int:
    checks = 0

    for bits in product((0, 1), repeat=8):
        rule = rule_from_bits(tuple(bits))
        for state in product((0, 1), repeat=N):
            state = tuple(state)
            next_state = step(state, rule)
            for perm in PERMS:
                left = step(permute_state(state, perm), rule)
                right = permute_state(next_state, perm)
                assert left == right
                checks += 1

    assert checks == 256 * 16 * 24
    return checks


def exhaustive_relay_check():
    witness_count = 0
    strong_moved_on_count = 0
    supporting_rules: set[tuple[int, ...]] = set()
    moved_on_rules: set[tuple[int, ...]] = set()
    canonical = None

    for bits_raw in product((0, 1), repeat=8):
        bits = tuple(bits_raw)
        rule = rule_from_bits(bits)

        for base0, pert0, source in hamming_one_pairs():
            witness = relay_witness(rule, base0, pert0, source)
            if witness is None:
                continue

            witness_count += 1
            supporting_rules.add(bits)

            if witness["mediator_moved_on_by_t2"]:
                strong_moved_on_count += 1
                moved_on_rules.add(bits)

            if canonical is None and witness["mediator_moved_on_by_t2"]:
                canonical = (bits, witness)

            # Role is attached to the consequence pattern, not the labels:
            # every permutation must carry the witness to the correspondingly
            # permuted source / mediator / downstream coordinates.
            for perm in PERMS:
                pb0 = permute_state(base0, perm)
                pp0 = permute_state(pert0, perm)
                ps = permute_index(source, perm)

                pw = relay_witness(rule, pb0, pp0, ps)
                assert pw is not None
                assert pw["mediator"] == permute_index(
                    witness["mediator"], perm
                )
                assert set(pw["downstream"]) == {
                    permute_index(i, perm)
                    for i in witness["downstream"]
                }

    assert witness_count == 768
    assert len(supporting_rules) == 28
    assert strong_moved_on_count == 576
    assert len(moved_on_rules) == 20
    assert canonical is not None

    return {
        "witnesses": witness_count,
        "supporting_rules": len(supporting_rules),
        "moved_on_witnesses": strong_moved_on_count,
        "moved_on_rules": len(moved_on_rules),
        "canonical": canonical,
    }


def label_privilege_negative_control() -> None:
    """A hard-coded special label fails the permutation test.

    This is exactly the sort of hidden LEGO G22 is trying to avoid.
    """

    def privileged_step(state: tuple[int, ...]) -> tuple[int, ...]:
        # Node 1 simply copies node 0. This rule privileges labels 0 and 1.
        return (
            state[0],
            state[0],
            state[2],
            state[3],
        )

    state = (1, 0, 0, 0)
    # Swap old labels 0 and 2.
    perm = (2, 1, 0, 3)

    left = privileged_step(permute_state(state, perm))
    right = permute_state(privileged_step(state), perm)

    assert left != right


def main() -> None:
    equivariance = exhaustive_equivariance_check()
    relay = exhaustive_relay_check()
    label_privilege_negative_control()

    bits, w = relay["canonical"]

    print("PASS S4 equivariance checks =", equivariance)
    print("PASS totalistic rules =", 256)
    print("PASS strict relay witnesses =", relay["witnesses"])
    print("PASS rules supporting relay =", relay["supporting_rules"])
    print("PASS moved-on relay witnesses =", relay["moved_on_witnesses"])
    print("PASS moved-on supporting rules =", relay["moved_on_rules"])
    print("PASS label-privileged negative control fails equivariance")
    print("CANONICAL rule bits =", bits)
    print("CANONICAL base0 =", w["base0"], "pert0 =", w["pert0"])
    print("CANONICAL source =", w["source"])
    print("CANONICAL base1 =", w["base1"], "pert1 =", w["pert1"])
    print("CANONICAL mediator =", w["mediator"])
    print("CANONICAL base2 =", w["base2"], "pert2 =", w["pert2"])
    print("CANONICAL downstream =", w["downstream"])
    print(
        "RESULT: under one uniform permutation-equivariant rule, the role "
        "'carrier of the distinction' can be individuated from the actual "
        "propagation pattern rather than assigned to a privileged label. "
        "The carrier role is relational/history-dependent, not a primitive "
        "sensor type."
    )


if __name__ == "__main__":
    main()
