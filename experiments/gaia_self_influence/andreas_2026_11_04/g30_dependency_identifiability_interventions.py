#!/usr/bin/env python3
"""Andreas G30: dependency identifiability depends on intervention repertoire.

G29 assumed a component->channel dependency matrix A was given.

G30 asks whether A itself can be learned from channel outputs.

Passive observation
-------------------
For m channels and k latent fault components:

    y = q * 1_m XOR A f

with unknown physical relation bit q and unknown component-fault vector f.

If q and f are unconstrained/unlabeled, the complete passive output support is

    Y(A) = span({1_m} union columns(A)).

Therefore two dependency matrices are passively indistinguishable iff their
augmented column spans are equal.

Named same-baseline intervention
--------------------------------
If component j can be toggled while q and every other component state are held
fixed between control and intervention, then

    y(f XOR e_j) XOR y(f) = A_j.

The actual dependency column becomes observable.

If q is NOT held fixed across the paired intervention, an unknown global flip
can enter the difference, so only A_j modulo complement is observable.

This explicitly separates:
- passive source correlation;
- prepared named component intervention;
- same-physical-baseline continuity across the intervention.

The script exhaustively checks every binary dependency matrix with:
    channels m = 2..4
    components k = 1..4

Total: 74,924 matrices.

REP/DER/DEM/NEG only. Component preparation and same-baseline control are
physical access assumptions, not consequences of passive data.
"""

from __future__ import annotations

from collections import defaultdict
from itertools import product


def columns_from_mask(
    channels: int,
    components: int,
    matrix_mask: int,
) -> tuple[int, ...]:
    cols = []
    for j in range(components):
        col = 0
        for c in range(channels):
            if (matrix_mask >> (j * channels + c)) & 1:
                col |= 1 << c
        cols.append(col)
    return tuple(cols)


def xor_span(vectors: tuple[int, ...]) -> tuple[int, ...]:
    values = {0}
    for vector in vectors:
        old = tuple(values)
        values.update(x ^ vector for x in old)
    return tuple(sorted(values))


def passive_support(columns: tuple[int, ...], channels: int) -> tuple[int, ...]:
    full = (1 << channels) - 1
    return xor_span((full,) + columns)


def brute_passive_outputs(
    columns: tuple[int, ...],
    channels: int,
) -> tuple[int, ...]:
    full = (1 << channels) - 1
    outputs = set()
    for q in (0, 1):
        for fault_mask in range(1 << len(columns)):
            y = q * full
            for j, col in enumerate(columns):
                if (fault_mask >> j) & 1:
                    y ^= col
            outputs.add(y)
    return tuple(sorted(outputs))


def quotient_signature(vector: int, channels: int) -> int:
    full = (1 << channels) - 1
    return min(vector, vector ^ full)


def passive_class_key(
    columns: tuple[int, ...],
    channels: int,
) -> tuple[int, ...]:
    return passive_support(columns, channels)


def exact_prepared_key(
    columns: tuple[int, ...],
    channels: int,
    prepared_components: tuple[int, ...],
) -> tuple:
    """Passive support + exact columns revealed by same-baseline interventions."""
    return (
        passive_class_key(columns, channels),
        tuple(columns[j] for j in prepared_components),
    )


def uncontrolled_baseline_prepared_key(
    columns: tuple[int, ...],
    channels: int,
    prepared_components: tuple[int, ...],
) -> tuple:
    """Passive support + prepared columns only modulo global q complement."""
    return (
        passive_class_key(columns, channels),
        tuple(
            quotient_signature(columns[j], channels)
            for j in prepared_components
        ),
    )


def all_matrices(channels: int, components: int):
    for matrix_mask in range(1 << (channels * components)):
        yield columns_from_mask(channels, components, matrix_mask)


def exhaustive_passive_equivalence_check() -> dict:
    expected_class_counts = {
        (2, 1): 2,
        (2, 2): 2,
        (2, 3): 2,
        (2, 4): 2,
        (3, 1): 4,
        (3, 2): 5,
        (3, 3): 5,
        (3, 4): 5,
        (4, 1): 8,
        (4, 2): 15,
        (4, 3): 16,
        (4, 4): 16,
    }

    expected_max_class = {
        (2, 1): 2,
        (2, 2): 12,
        (2, 3): 56,
        (2, 4): 240,
        (3, 1): 2,
        (3, 2): 24,
        (3, 3): 336,
        (3, 4): 3360,
        (4, 1): 2,
        (4, 2): 24,
        (4, 3): 1344,
        (4, 4): 40320,
    }

    total = 0
    support_checks = 0
    by_shape = {}

    for channels in range(2, 5):
        for components in range(1, 5):
            classes: dict[tuple[int, ...], int] = defaultdict(int)
            count = 0

            for columns in all_matrices(channels, components):
                count += 1
                total += 1

                analytical = passive_support(columns, channels)
                brute = brute_passive_outputs(columns, channels)
                assert analytical == brute
                support_checks += 1

                classes[analytical] += 1

            assert len(classes) == expected_class_counts[(channels, components)]
            assert max(classes.values()) == expected_max_class[(channels, components)]

            by_shape[(channels, components)] = {
                "matrices": count,
                "passive_classes": len(classes),
                "largest_passive_class": max(classes.values()),
            }

    assert total == 74924
    assert support_checks == total

    return {
        "matrices": total,
        "passive_support_checks": support_checks,
        "by_shape": by_shape,
    }


def all_named_same_baseline_interventions_identify_matrix() -> dict:
    checked = 0
    class_counts = {}

    for channels in range(2, 5):
        for components in range(1, 5):
            classes: dict[tuple, int] = defaultdict(int)
            selected = tuple(range(components))

            for columns in all_matrices(channels, components):
                key = exact_prepared_key(columns, channels, selected)
                classes[key] += 1
                checked += 1

            total_matrices = 1 << (channels * components)
            assert len(classes) == total_matrices
            assert max(classes.values()) == 1
            class_counts[(channels, components)] = len(classes)

    assert checked == 74924
    return {
        "matrices_checked": checked,
        "all_components_prepared_classes": class_counts,
    }


def uncontrolled_q_interventions_leave_complement_gauge() -> dict:
    checked = 0
    by_shape = {}

    for channels in range(2, 5):
        for components in range(1, 5):
            selected = tuple(range(components))
            classes: dict[tuple, int] = defaultdict(int)

            for columns in all_matrices(channels, components):
                key = uncontrolled_baseline_prepared_key(
                    columns,
                    channels,
                    selected,
                )
                classes[key] += 1
                checked += 1

            # Each named column is known only modulo complement, giving
            # 2^(m-1) possibilities per named column.
            expected_classes = 1 << ((channels - 1) * components)
            assert len(classes) == expected_classes

            # Complement each of k columns independently: 2^k matrices per
            # fully quotient-resolved prepared class.
            assert set(classes.values()) == {1 << components}

            by_shape[(channels, components)] = {
                "classes": len(classes),
                "matrices_per_class": 1 << components,
            }

    assert checked == 74924
    return {
        "matrices_checked": checked,
        "by_shape": by_shape,
    }


def partial_intervention_refinement_check() -> dict:
    results = {}

    for channels, components in ((3, 3), (4, 3)):
        counts = []
        max_sizes = []

        for prepared_count in range(components + 1):
            selected = tuple(range(prepared_count))
            classes: dict[tuple, int] = defaultdict(int)

            for columns in all_matrices(channels, components):
                key = exact_prepared_key(
                    columns,
                    channels,
                    selected,
                )
                classes[key] += 1

            counts.append(len(classes))
            max_sizes.append(max(classes.values()))

        if channels == 3:
            assert counts == [5, 22, 112, 512]
            assert max_sizes == [336, 48, 8, 1]
        else:
            assert counts == [16, 100, 704, 4096]
            assert max_sizes == [1344, 96, 8, 1]

        results[(channels, components)] = {
            "class_counts_by_prepared_prefix": counts,
            "largest_class_by_prepared_prefix": max_sizes,
        }

    return results


def explicit_counterexamples() -> dict:
    channels = 3

    # Passive-equivalent but prepared-component labels differ.
    a = (0b000, 0b001)
    b = (0b001, 0b000)
    assert passive_support(a, channels) == passive_support(b, channels)

    # Preparing named component 0 with a fixed baseline distinguishes them.
    assert a[0] != b[0]

    # Passive-equivalent pair that remains indistinguishable even when named
    # component 1 is toggled if q is allowed to flip between control and test.
    c = (0b000, 0b001)
    d = (0b000, 0b110)
    assert passive_support(c, channels) == passive_support(d, channels)
    assert c[1] != d[1]
    assert quotient_signature(c[1], channels) == quotient_signature(
        d[1],
        channels,
    )

    # Same-baseline preparation distinguishes c vs d exactly.
    assert exact_prepared_key(c, channels, (1,)) != exact_prepared_key(
        d,
        channels,
        (1,),
    )

    # Uncontrolled-baseline preparation does not.
    assert uncontrolled_baseline_prepared_key(
        c,
        channels,
        (1,),
    ) == uncontrolled_baseline_prepared_key(
        d,
        channels,
        (1,),
    )

    return {
        "passive_same_label_swap": {
            "A": a,
            "B": b,
            "support": passive_support(a, channels),
        },
        "same_baseline_required": {
            "A": c,
            "B": d,
            "exact_columns": (c[1], d[1]),
            "quotient_signature": quotient_signature(c[1], channels),
        },
    }


def passive_model_reparameterization_check() -> dict:
    """Invertible component basis changes preserve passive output support."""
    # For k=2 the nontrivial invertible reparameterization:
    # (a,b) -> (a, a XOR b).
    checked = 0

    for channels in range(2, 5):
        for a in range(1 << channels):
            for b in range(1 << channels):
                original = (a, b)
                transformed = (a, a ^ b)
                assert passive_support(
                    original,
                    channels,
                ) == passive_support(
                    transformed,
                    channels,
                )
                checked += 1

    return {"basis_change_cases": checked}


def main() -> None:
    passive = exhaustive_passive_equivalence_check()
    prepared = all_named_same_baseline_interventions_identify_matrix()
    uncontrolled = uncontrolled_q_interventions_leave_complement_gauge()
    partial = partial_intervention_refinement_check()
    counterexamples = explicit_counterexamples()
    reparameterization = passive_model_reparameterization_check()

    print("PASS all dependency matrices =", passive["matrices"])
    print("PASS passive support span theorem =", passive["passive_support_checks"])
    print("PASS passive class geometry =", passive["by_shape"])
    print("PASS all named same-baseline interventions identify full matrix =", prepared)
    print("PASS uncontrolled-q interventions retain per-column complement gauge =", uncontrolled)
    print("PASS partial prepared intervention refinement =", partial)
    print("PASS explicit passive/intervention counterexamples =", counterexamples)
    print("PASS passive invertible component reparameterization =", reparameterization)
    print(
        "RESULT: a source dependency graph is not identifiable from passive "
        "channel outputs when fault components are latent. Passive data identify "
        "only the augmented output subspace span(1, columns(A)). Named component "
        "interventions can refine this equivalence, but exact dependency columns "
        "are learned only if the intervention preserves the physical baseline "
        "q and other component states. If that cross-intervention continuity "
        "is not controlled, each prepared column remains observable only modulo "
        "the same global complement gauge."
    )


if __name__ == "__main__":
    main()
