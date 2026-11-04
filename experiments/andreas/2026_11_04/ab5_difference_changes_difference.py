#!/usr/bin/env python3
"""Andreas AB5: one distinction changes the consequence of another.

Question from Roger's antibuild correction
------------------------------------------
Once a distinction is operative, can it itself change which later
distinctions can make a difference, without installing a separate graph,
sensor type, or access bit?

Representation
--------------
Reuse the anonymous four-bit totalistic family from AB3/AB4:

    F_i(x) = f(x_i, k_i),

where k_i is the number of 1s among the other three coordinates.

All four represented positions obey the same rule. There is no primitive
edge set in the update rule.

For a represented state x, define the discrete first derivative

    D_j F_i(x) = F_i(x) XOR F_i(x with bit j flipped).

This is a COUNTERFACTUAL diagnostic: it says whether a one-bit distinction
at j would change next consequence i in the chosen model.

Define the mixed second derivative

    D_j D_k F_i(x)
      = F_i(x)
        XOR F_i(x^j)
        XOR F_i(x^k)
        XOR F_i(x^j^k).

If this is 1, then the presence/absence of distinction j changes whether
distinction k affects the next consequence at i.

Equivalently, if one draws a derived state-dependent influence graph with
edge k->i when D_k F_i(x)=1, then D_j D_k F_i(x)=1 means flipping j toggles
that derived edge.

This is an exact representation-level answer to:
"how can one distinction help determine which further distinctions are
possible/consequential?"

Critical limit
--------------
The derivative uses counterfactual one-bit alternatives supplied by the
analyst. It does NOT prove those alternatives are physically preparable or
that the derived influence edge is an actually available contact. Roger R27
already showed why a status/access representation is not physical access
unless it couples to a real event channel.

REP / DER / DEM / NEG. Not a physical microevent GEN.
"""

from __future__ import annotations

from collections import Counter
from itertools import permutations, product


N = 4
RULE_KEYS = tuple((x, k) for x in (0, 1) for k in range(N))
PERMS = tuple(permutations(range(N)))


def rule_from_bits(bits: tuple[int, ...]) -> dict[tuple[int, int], int]:
    assert len(bits) == 8
    return dict(zip(RULE_KEYS, bits))


def step(
    state: tuple[int, ...],
    rule: dict[tuple[int, int], int],
) -> tuple[int, ...]:
    return tuple(
        rule[
            (
                state[i],
                sum(state[j] for j in range(N) if j != i),
            )
        ]
        for i in range(N)
    )


def flip(
    state: tuple[int, ...],
    *indices: int,
) -> tuple[int, ...]:
    out = list(state)
    for i in indices:
        out[i] ^= 1
    return tuple(out)


def first_derivative(
    state: tuple[int, ...],
    rule: dict[tuple[int, int], int],
    source: int,
    target: int,
) -> int:
    base = step(state, rule)
    changed = step(flip(state, source), rule)
    return base[target] ^ changed[target]


def second_derivative(
    state: tuple[int, ...],
    rule: dict[tuple[int, int], int],
    j: int,
    k: int,
    target: int,
) -> int:
    assert j != k
    y00 = step(state, rule)[target]
    y10 = step(flip(state, j), rule)[target]
    y01 = step(flip(state, k), rule)[target]
    y11 = step(flip(state, j, k), rule)[target]
    return y00 ^ y10 ^ y01 ^ y11


def influence_graph(
    state: tuple[int, ...],
    rule: dict[tuple[int, int], int],
) -> frozenset[tuple[int, int]]:
    return frozenset(
        (source, target)
        for source in range(N)
        for target in range(N)
        if first_derivative(state, rule, source, target)
    )


def permute_state(
    state: tuple[int, ...],
    perm: tuple[int, ...],
) -> tuple[int, ...]:
    """Move old coordinate i to new coordinate perm[i]."""
    out = [0] * N
    for old_i, new_i in enumerate(perm):
        out[new_i] = state[old_i]
    return tuple(out)


def permute_edge(
    edge: tuple[int, int],
    perm: tuple[int, ...],
) -> tuple[int, int]:
    return perm[edge[0]], perm[edge[1]]


def exhaustive_context_dependence() -> dict:
    total = 0
    nonzero = 0
    third_target = 0

    rules_with_second_order: set[tuple[int, ...]] = set()
    rules_without_second_order: list[tuple[int, ...]] = []
    rule_histogram: Counter[int] = Counter()

    canonical_witness = None

    for bits_raw in product((0, 1), repeat=8):
        bits = tuple(bits_raw)
        rule = rule_from_bits(bits)
        rule_nonzero = 0

        for state_raw in product((0, 1), repeat=N):
            state = tuple(state_raw)

            for j in range(N):
                for k in range(N):
                    if j == k:
                        continue
                    for target in range(N):
                        total += 1
                        d2 = second_derivative(
                            state,
                            rule,
                            j,
                            k,
                            target,
                        )
                        if not d2:
                            continue

                        nonzero += 1
                        rule_nonzero += 1
                        rules_with_second_order.add(bits)

                        if target not in (j, k):
                            third_target += 1

                        if canonical_witness is None and target not in (j, k):
                            before = first_derivative(
                                state,
                                rule,
                                k,
                                target,
                            )
                            after = first_derivative(
                                flip(state, j),
                                rule,
                                k,
                                target,
                            )
                            assert before != after

                            canonical_witness = {
                                "rule_bits": bits,
                                "state": state,
                                "context_distinction": j,
                                "tested_distinction": k,
                                "target": target,
                                "effect_before": before,
                                "effect_after": after,
                                "graph_before": tuple(
                                    sorted(influence_graph(state, rule))
                                ),
                                "graph_after": tuple(
                                    sorted(
                                        influence_graph(
                                            flip(state, j),
                                            rule,
                                        )
                                    )
                                ),
                            }

        rule_histogram[rule_nonzero] += 1

        if rule_nonzero == 0:
            rules_without_second_order.append(bits)

    assert total == 256 * 16 * 4 * 3 * 4
    assert total == 196_608
    assert nonzero == 98_304
    assert third_target == 49_152

    assert len(rules_with_second_order) == 248
    assert len(rules_without_second_order) == 8

    assert rule_histogram == {
        0: 8,
        192: 48,
        384: 144,
        576: 48,
        768: 8,
    }

    expected_no_interaction = {
        (0, 0, 0, 0, 0, 0, 0, 0),
        (0, 0, 0, 0, 1, 1, 1, 1),
        (0, 1, 0, 1, 0, 1, 0, 1),
        (0, 1, 0, 1, 1, 0, 1, 0),
        (1, 0, 1, 0, 0, 1, 0, 1),
        (1, 0, 1, 0, 1, 0, 1, 0),
        (1, 1, 1, 1, 0, 0, 0, 0),
        (1, 1, 1, 1, 1, 1, 1, 1),
    }
    assert set(rules_without_second_order) == expected_no_interaction

    assert canonical_witness is not None

    return {
        "total": total,
        "nonzero": nonzero,
        "third_target": third_target,
        "rules_with_second_order": len(rules_with_second_order),
        "rules_without_second_order": tuple(rules_without_second_order),
        "rule_histogram": dict(rule_histogram),
        "canonical_witness": canonical_witness,
    }


def graph_change_equivalence_check() -> dict:
    """D_j D_k F_i exactly matches toggling of influence edge k->i."""
    checked = 0
    changed_contexts = 0
    contexts_with_third_relation_change = 0

    for bits_raw in product((0, 1), repeat=8):
        rule = rule_from_bits(tuple(bits_raw))

        for state_raw in product((0, 1), repeat=N):
            state = tuple(state_raw)
            graph = influence_graph(state, rule)

            for j in range(N):
                other = flip(state, j)
                graph_other = influence_graph(other, rule)
                symmetric_difference = graph ^ graph_other

                if graph != graph_other:
                    changed_contexts += 1

                if any(
                    source != j and target != j
                    for source, target in symmetric_difference
                ):
                    contexts_with_third_relation_change += 1

                for k in range(N):
                    if k == j:
                        continue
                    for target in range(N):
                        d2 = second_derivative(
                            state,
                            rule,
                            j,
                            k,
                            target,
                        )
                        toggled = ((k, target) in graph) ^ (
                            (k, target) in graph_other
                        )
                        assert bool(d2) == toggled
                        checked += 1

    assert checked == 196_608
    assert changed_contexts == 14_592
    assert contexts_with_third_relation_change == 14_592

    return {
        "derivative_edge_equivalences": checked,
        "one_bit_contexts_with_graph_change": changed_contexts,
        "one_bit_contexts_with_third_relation_change":
            contexts_with_third_relation_change,
    }


def permutation_covariance_check() -> int:
    """The derived influence relation follows label permutations."""
    checked = 0

    for bits_raw in product((0, 1), repeat=8):
        rule = rule_from_bits(tuple(bits_raw))

        for state_raw in product((0, 1), repeat=N):
            state = tuple(state_raw)
            graph = influence_graph(state, rule)

            for perm in PERMS:
                permuted_state = permute_state(state, perm)
                permuted_graph = influence_graph(permuted_state, rule)
                expected = frozenset(
                    permute_edge(edge, perm)
                    for edge in graph
                )
                assert permuted_graph == expected
                checked += 1

    assert checked == 256 * 16 * 24
    return checked


def affine_family_explanation_check(
    zero_rules: tuple[tuple[int, ...], ...],
) -> None:
    """The eight zero-second-derivative totalistic rules are affine.

    For four Boolean coordinates, a permutation-equivariant affine local rule
    has form

        c XOR a*x_i XOR b*parity(other three),

    with c,a,b in {0,1}: exactly 8 rules.
    """
    generated = set()

    for c, a, b in product((0, 1), repeat=3):
        bits = []
        for own, count_other in RULE_KEYS:
            parity_other = count_other & 1
            bits.append(c ^ (a & own) ^ (b & parity_other))
        generated.add(tuple(bits))

    assert len(generated) == 8
    assert generated == set(zero_rules)


def main() -> None:
    result = exhaustive_context_dependence()
    graph_result = graph_change_equivalence_check()
    covariance = permutation_covariance_check()
    affine_family_explanation_check(
        result["rules_without_second_order"]
    )

    witness = result["canonical_witness"]

    print("PASS ordered second-derivative tests =", result["total"])
    print("PASS nonzero mixed derivatives =", result["nonzero"])
    print("PASS nonzero with third target =", result["third_target"])
    print(
        "PASS rules with context-dependent distinction effects =",
        result["rules_with_second_order"],
        "/ 256",
    )
    print(
        "PASS rules with no mixed interaction =",
        len(result["rules_without_second_order"]),
        "(exact permutation-equivariant affine family)",
    )
    print("PASS rule histogram =", result["rule_histogram"])
    print(
        "PASS derivative<->derived-edge equivalences =",
        graph_result["derivative_edge_equivalences"],
    )
    print(
        "PASS one-bit contexts changing derived influence graph =",
        graph_result["one_bit_contexts_with_graph_change"],
        "/ 16384",
    )
    print(
        "PASS every such graph change also changes a relation not incident "
        "to the original context bit =",
        graph_result[
            "one_bit_contexts_with_third_relation_change"
        ],
    )
    print("PASS S4 covariance of derived influence graph =", covariance)

    print("WITNESS rule =", witness["rule_bits"])
    print("WITNESS state =", witness["state"])
    print(
        "WITNESS context distinction j =",
        witness["context_distinction"],
    )
    print(
        "WITNESS tested distinction k =",
        witness["tested_distinction"],
    )
    print("WITNESS target i =", witness["target"])
    print(
        "WITNESS effect k->i before/after context distinction =",
        witness["effect_before"],
        "->",
        witness["effect_after"],
    )
    print("WITNESS graph before =", witness["graph_before"])
    print("WITNESS graph after =", witness["graph_after"])

    print(
        "RESULT: in the anonymous rule family, a distinction can change "
        "whether another distinction would have a later consequence. Thus "
        "the effective influence structure need not be fixed before the "
        "distinctions; it can be context-dependent. The result is structural "
        "and counterfactual only: physical accessibility of the tested "
        "alternatives is a separate requirement."
    )


if __name__ == "__main__":
    main()
