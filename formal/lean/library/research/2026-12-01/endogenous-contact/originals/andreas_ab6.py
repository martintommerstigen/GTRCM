#!/usr/bin/env python3
"""Andreas AB6: endogenous reconfiguration of the local event repertoire.

Purpose
-------
AB5 showed, counterfactually, that one distinction can change the influence
of another. AB6 strengthens this inside the same anonymous toy family by
removing the separate graph/access bit.

Representation
--------------
Four Boolean coordinates obey one uniform totalistic local rule

    desired_i(x) = f(x_i, k_i),

where k_i is the number of 1s among the other three coordinates.

We now interpret the rule asynchronously. A local event E_i is AVAILABLE in
represented state x iff applying the uniform rule at coordinate i would
actually change that coordinate:

    i in Gamma(x)  iff  desired_i(x) != x_i.

If E_i is taken, only coordinate i is replaced by desired_i(x).

Thus Gamma(x) is not a separately represented access register or primitive
edge list. It is derived from current state plus the same anonymous rule.

Questions
---------
1. Can one lawful local event change Gamma?
2. Can it OPEN a different event that was unavailable before?
3. Can a newly opened event, if subsequently taken, open a third event?
4. Are these roles permutation-covariant rather than tied to labels?

Important limit
---------------
The program enumerates branches by choosing available events. It does NOT
derive nature's event selector / JA rule. Availability (non-NEI) is not actual
occurrence. The asynchronous semantics itself is also analyst-chosen REP.

REP / DER / DEM / NEG / OPEN.
"""

from __future__ import annotations

from collections import Counter
from itertools import permutations, product


N = 4
RULE_KEYS = tuple((own, count_other) for own in (0, 1) for count_other in range(N))
PERMS = tuple(permutations(range(N)))


def rule_from_bits(bits: tuple[int, ...]) -> dict[tuple[int, int], int]:
    assert len(bits) == 8
    return dict(zip(RULE_KEYS, bits))


def desired(
    state: tuple[int, ...],
    rule: dict[tuple[int, int], int],
    index: int,
) -> int:
    return rule[
        (
            state[index],
            sum(state[j] for j in range(N) if j != index),
        )
    ]


def gamma(
    state: tuple[int, ...],
    rule: dict[tuple[int, int], int],
) -> frozenset[int]:
    return frozenset(
        i
        for i in range(N)
        if desired(state, rule, i) != state[i]
    )


def take_event(
    state: tuple[int, ...],
    rule: dict[tuple[int, int], int],
    index: int,
) -> tuple[int, ...]:
    assert index in gamma(state, rule)
    out = list(state)
    out[index] = desired(state, rule, index)
    return tuple(out)


def permute_state(
    state: tuple[int, ...],
    perm: tuple[int, ...],
) -> tuple[int, ...]:
    out = [0] * N
    for old_i, new_i in enumerate(perm):
        out[new_i] = state[old_i]
    return tuple(out)


def exhaustive_repertoire_change() -> dict:
    counts = Counter()
    rules_opening_other: set[tuple[int, ...]] = set()
    rules_with_cascade: set[tuple[int, ...]] = set()
    opening_histogram = Counter()
    cascade_histogram = Counter()

    witness = None

    for bits_raw in product((0, 1), repeat=8):
        bits = tuple(bits_raw)
        rule = rule_from_bits(bits)

        openings_in_rule = 0
        cascades_in_rule = 0

        for state_raw in product((0, 1), repeat=N):
            state = tuple(state_raw)
            before = gamma(state, rule)

            for first in sorted(before):
                counts["available_events"] += 1

                state1 = take_event(state, rule, first)
                after = gamma(state1, rule)

                opened = after - before
                closed = before - after

                if after != before:
                    counts["events_changing_gamma"] += 1

                if closed:
                    counts["events_closing_any"] += 1

                opened_other = frozenset(
                    i for i in opened if i != first
                )

                if opened_other:
                    counts["events_opening_other"] += 1
                    openings_in_rule += 1
                    rules_opening_other.add(bits)

                for second in sorted(opened_other):
                    # second is guaranteed unavailable before first and
                    # available after first.
                    assert second not in before
                    assert second in after

                    state2 = take_event(state1, rule, second)
                    after2 = gamma(state2, rule)

                    newly_opened_third = frozenset(
                        i
                        for i in after2 - after
                        if i not in (first, second)
                    )

                    if not newly_opened_third:
                        continue

                    counts["three_role_cascades"] += 1
                    cascades_in_rule += 1
                    rules_with_cascade.add(bits)

                    if witness is None:
                        witness = {
                            "rule_bits": bits,
                            "state0": state,
                            "gamma0": tuple(sorted(before)),
                            "first": first,
                            "state1": state1,
                            "gamma1": tuple(sorted(after)),
                            "second": second,
                            "state2": state2,
                            "gamma2": tuple(sorted(after2)),
                            "third_opened": tuple(
                                sorted(newly_opened_third)
                            ),
                        }

        opening_histogram[openings_in_rule] += 1
        cascade_histogram[cascades_in_rule] += 1

    assert counts["available_events"] == 8_192
    assert counts["events_opening_other"] == 1_792
    assert counts["three_role_cascades"] == 1_152

    assert len(rules_opening_other) == 140
    assert len(rules_with_cascade) == 32
    assert witness is not None

    return {
        "counts": dict(counts),
        "rules_opening_other": len(rules_opening_other),
        "rules_with_cascade": len(rules_with_cascade),
        "opening_histogram": dict(opening_histogram),
        "cascade_histogram": dict(cascade_histogram),
        "witness": witness,
    }


def permutation_covariance_check() -> dict:
    gamma_checks = 0
    event_checks = 0

    for bits_raw in product((0, 1), repeat=8):
        rule = rule_from_bits(tuple(bits_raw))

        for state_raw in product((0, 1), repeat=N):
            state = tuple(state_raw)
            available = gamma(state, rule)

            for perm in PERMS:
                pstate = permute_state(state, perm)
                pavailable = gamma(pstate, rule)

                expected = frozenset(perm[i] for i in available)
                assert pavailable == expected
                gamma_checks += 1

                for i in available:
                    left = take_event(
                        pstate,
                        rule,
                        perm[i],
                    )
                    right = permute_state(
                        take_event(state, rule, i),
                        perm,
                    )
                    assert left == right
                    event_checks += 1

    assert gamma_checks == 256 * 16 * 24
    # Sum of |Gamma| over all rule/state contexts is 8192, then 24 perms.
    assert event_checks == 8_192 * 24

    return {
        "gamma_covariance": gamma_checks,
        "event_covariance": event_checks,
    }


def no_access_label_negative_control() -> None:
    """Changing an external status label alone must not change Gamma.

    This mimics Roger R27's warning: a bit called 'access' is physically empty
    unless it enters a real event rule.
    """
    bits = (0, 0, 1, 0, 0, 1, 0, 0)
    rule = rule_from_bits(bits)
    state = (0, 0, 1, 1)

    gamma_before = gamma(state, rule)

    for fake_access_label in (0, 1):
        # Deliberately unused by desired()/gamma().
        _ = fake_access_label
        assert gamma(state, rule) == gamma_before


def selector_gap_check() -> None:
    """A state may have multiple available events; Gamma does not choose JA."""
    rule = rule_from_bits((0, 0, 1, 0, 0, 1, 0, 0))
    state = (0, 0, 1, 1)
    available = gamma(state, rule)

    assert available == frozenset({0, 1})

    next0 = take_event(state, rule, 0)
    next1 = take_event(state, rule, 1)

    assert next0 != next1

    # The rule+state licenses at least two different continuations.
    # No deterministic selector has been derived by Gamma itself.
    assert len({next0, next1}) == 2


def main() -> None:
    result = exhaustive_repertoire_change()
    covariance = permutation_covariance_check()
    no_access_label_negative_control()
    selector_gap_check()

    c = result["counts"]
    w = result["witness"]

    print("PASS available local events =", c["available_events"])
    print(
        "PASS events changing Gamma =",
        c["events_changing_gamma"],
    )
    print(
        "PASS events opening at least one different event =",
        c["events_opening_other"],
    )
    print(
        "PASS anonymous rules with such opening =",
        result["rules_opening_other"],
        "/ 256",
    )
    print(
        "PASS three-role availability cascades =",
        c["three_role_cascades"],
    )
    print(
        "PASS anonymous rules with cascades =",
        result["rules_with_cascade"],
        "/ 256",
    )
    print("PASS Gamma S4 covariance =", covariance["gamma_covariance"])
    print(
        "PASS local-event S4 covariance =",
        covariance["event_covariance"],
    )
    print("PASS fake unused access label has no effect")
    print("PASS Gamma can contain multiple continuations: non-NEI != JA")

    print("WITNESS rule =", w["rule_bits"])
    print("WITNESS state0 =", w["state0"], "Gamma0 =", w["gamma0"])
    print(
        "WITNESS first event =",
        w["first"],
        "state1 =",
        w["state1"],
        "Gamma1 =",
        w["gamma1"],
    )
    print(
        "WITNESS newly opened second event =",
        w["second"],
        "state2 =",
        w["state2"],
        "Gamma2 =",
        w["gamma2"],
    )
    print("WITNESS third events newly opened =", w["third_opened"])

    print(
        "RESULT: in an anonymous asynchronous REP, the set of lawful next "
        "local events can be a consequence of the current distinctions rather "
        "than a separately stored topology/access graph. One allowed event can "
        "open another, which can open a third. But Gamma only defines possible "
        "continuations; it does not select which one becomes actual JA."
    )


if __name__ == "__main__":
    main()
