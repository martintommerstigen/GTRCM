#!/usr/bin/env python3
"""Andreas G29: channel dependency gauge and common-mode fault observability.

G28 showed that multiple continuity channels only help if their error relations
are genuinely different. G29 makes "different source path" explicit.

Model
-----
There are m channels and k possible error-generating components.

A is an m x k binary dependency matrix:
    A[c,j] = 1  iff component j can flip channel c.

For one temporal relation bit, the observed channel vector is

    y = q * 1_m XOR A f

where:
- q in {0,1} is the unknown true physical relational-change bit;
- f in F2^k is the component-fault pattern.

Because q is unknown, channel error vectors v and v XOR 1_m are
observationally equivalent: one can be reinterpreted as the other with q
globally flipped.

Thus component-fault diagnosis lives in the quotient

    F2^m / span{1_m}.

A common-mode fault column 1_m is not distinguishable from a physical q flip.

Define quotient signature:
    sig(f) = canonical class of A f modulo global all-channel complement.

Define quotient fault distance d_Q(A) as the minimum Hamming weight of a
nonzero component-fault pattern f whose channel effect A f lies in
{0, 1_m}. If no such nonzero f exists, d_Q = infinity.

Then:
    detect every component-fault pattern of weight <= t
        iff d_Q > t

    uniquely correct/localize every fault pattern of weight <= t
        iff d_Q > 2t

For t=1 this reduces to:
- every dependency column must be non-constant (neither all-0 nor all-1);
- columns must be distinct modulo complement to localize one component.

The script exhaustively verifies these claims for all binary dependency
matrices with:
    channels m = 2..4
    components k = 1..4

Total matrices:
    sum 2^(m*k) = 74,924.

REP/DER/DEM/NEG only. A itself is an architectural/source-provenance model,
not learned here.
"""

from __future__ import annotations

from itertools import combinations


INF = 10**9


def columns_from_matrix_mask(
    channels: int,
    components: int,
    matrix_mask: int,
) -> tuple[int, ...]:
    """Column j is an m-bit channel-effect vector."""
    columns = []
    for j in range(components):
        col = 0
        for c in range(channels):
            bit_index = j * channels + c
            if (matrix_mask >> bit_index) & 1:
                col |= 1 << c
        columns.append(col)
    return tuple(columns)


def effect(columns: tuple[int, ...], fault_mask: int) -> int:
    out = 0
    for j, col in enumerate(columns):
        if (fault_mask >> j) & 1:
            out ^= col
    return out


def quotient_signature(channel_effect: int, channels: int) -> int:
    full = (1 << channels) - 1
    return min(channel_effect, channel_effect ^ full)


def quotient_fault_distance(
    columns: tuple[int, ...],
    channels: int,
) -> int:
    best = INF
    full = (1 << channels) - 1

    for fault_mask in range(1, 1 << len(columns)):
        v = effect(columns, fault_mask)
        if v in (0, full):
            best = min(best, fault_mask.bit_count())

    return best


def fault_patterns_upto(components: int, budget: int) -> tuple[int, ...]:
    out = [0]
    for weight in range(1, min(budget, components) + 1):
        for chosen in combinations(range(components), weight):
            mask = 0
            for j in chosen:
                mask |= 1 << j
            out.append(mask)
    return tuple(out)


def actual_detect_all(
    columns: tuple[int, ...],
    channels: int,
    budget: int,
) -> bool:
    for f in fault_patterns_upto(len(columns), budget):
        if f == 0:
            continue
        if quotient_signature(effect(columns, f), channels) == 0:
            return False
    return True


def actual_correct_all(
    columns: tuple[int, ...],
    channels: int,
    budget: int,
) -> bool:
    seen: dict[int, int] = {}

    for f in fault_patterns_upto(len(columns), budget):
        sig = quotient_signature(effect(columns, f), channels)
        if sig in seen and seen[sig] != f:
            return False
        seen[sig] = f

    return True


def one_fault_column_criterion(
    columns: tuple[int, ...],
    channels: int,
) -> tuple[bool, bool]:
    full = (1 << channels) - 1

    detectable = all(col not in (0, full) for col in columns)

    signatures = [
        quotient_signature(col, channels)
        for col in columns
    ]
    localizable = (
        detectable
        and len(signatures) == len(set(signatures))
    )

    return detectable, localizable


def exhaustive_matrix_check() -> dict:
    total = 0
    by_shape: dict[tuple[int, int], int] = {}
    t_checks = 0

    detectable_one = 0
    localizable_one = 0
    invisible_common_mode_matrices = 0

    for channels in range(2, 5):
        for components in range(1, 5):
            count = 0
            matrix_count = 1 << (channels * components)

            for matrix_mask in range(matrix_count):
                columns = columns_from_matrix_mask(
                    channels,
                    components,
                    matrix_mask,
                )
                count += 1
                total += 1

                d = quotient_fault_distance(columns, channels)

                detect1, localize1 = one_fault_column_criterion(
                    columns,
                    channels,
                )
                assert actual_detect_all(columns, channels, 1) == detect1
                assert actual_correct_all(columns, channels, 1) == localize1

                if detect1:
                    detectable_one += 1
                if localize1:
                    localizable_one += 1

                full = (1 << channels) - 1
                if any(col == full for col in columns):
                    invisible_common_mode_matrices += 1

                for budget in (1, 2):
                    actual_d = actual_detect_all(
                        columns,
                        channels,
                        budget,
                    )
                    actual_c = actual_correct_all(
                        columns,
                        channels,
                        budget,
                    )

                    assert actual_d == (d > budget)
                    assert actual_c == (d > 2 * budget)
                    t_checks += 1

            by_shape[(channels, components)] = count

    expected_total = sum(
        1 << (m * k)
        for m in range(2, 5)
        for k in range(1, 5)
    )
    assert total == expected_total == 74924

    return {
        "matrices": total,
        "by_shape": by_shape,
        "budget_checks": t_checks,
        "detectable_one": detectable_one,
        "localizable_one": localizable_one,
        "matrices_with_explicit_all_channel_component": invisible_common_mode_matrices,
    }


def two_channel_no_localization_check() -> dict:
    """With only two channels there is only one nonzero quotient signature."""
    channels = 2
    full = 0b11

    nonconstant_columns = [
        col for col in range(1 << channels)
        if col not in (0, full)
    ]
    assert nonconstant_columns == [0b01, 0b10]

    signatures = {
        quotient_signature(col, channels)
        for col in nonconstant_columns
    }
    assert signatures == {0b01}

    # Any two distinct detectable one-fault component paths are complements,
    # hence observationally identical once unknown q is quotiented out.
    return {
        "detectable_column_patterns": nonconstant_columns,
        "quotient_signatures": signatures,
        "can_localize_two_distinct_components": False,
    }


def three_channel_examples() -> dict:
    channels = 3

    # Three components each affect a different single channel.
    single_channel_columns = (0b001, 0b010, 0b100)
    d = quotient_fault_distance(single_channel_columns, channels)
    # Each single component is distinct and localizable, but all three faults
    # together XOR to 111, which is gauge-equivalent to a physical q flip.
    assert d == 3
    assert actual_detect_all(single_channel_columns, channels, 1)
    assert actual_correct_all(single_channel_columns, channels, 1)

    # Component X affects channels 0 and 1: 011.
    # Component Y affects only channel 2: 100.
    # These are complements, so with unknown q their one-fault signatures are
    # identical and the component cannot be localized.
    complement_pair = (0b011, 0b100)
    assert actual_detect_all(complement_pair, channels, 1)
    assert not actual_correct_all(complement_pair, channels, 1)
    assert quotient_fault_distance(complement_pair, channels) == 2

    # A pure common-mode component affects every channel.
    common_mode = (0b111,)
    assert not actual_detect_all(common_mode, channels, 1)
    assert quotient_fault_distance(common_mode, channels) == 1

    return {
        "three_single_channel_components": {
            "columns": single_channel_columns,
            "one_fault_detect": True,
            "one_fault_localize": True,
            "quotient_distance": 3,
            "three_simultaneous_faults_become_global_gauge": True,
        },
        "complement_pair": {
            "columns": complement_pair,
            "one_fault_detect": True,
            "one_fault_localize": False,
            "quotient_distance": 2,
        },
        "common_mode": {
            "columns": common_mode,
            "one_fault_detect": False,
            "one_fault_localize": False,
            "quotient_distance": 1,
        },
    }


def common_mode_is_physical_change_gauge_check() -> dict:
    """All-channel fault vs true q flip produce identical observations."""
    for channels in range(2, 6):
        full = (1 << channels) - 1

        for q in (0, 1):
            no_fault = q * full
            common_fault = no_fault ^ full
            opposite_q_no_fault = (q ^ 1) * full

            assert common_fault == opposite_q_no_fault

    return {
        "checked_channels": (2, 3, 4, 5),
        "result": "all-channel fault is observationally equivalent to physical q flip",
    }


def url_count_no_independence_check() -> None:
    """Duplicating a dependency column creates no new one-fault signature."""
    channels = 4

    original = (0b0011,)
    duplicated = (0b0011, 0b0011)

    assert actual_detect_all(original, channels, 1)
    assert not actual_correct_all(duplicated, channels, 1)

    sig0 = quotient_signature(duplicated[0], channels)
    sig1 = quotient_signature(duplicated[1], channels)
    assert sig0 == sig1


def main() -> None:
    exhaustive = exhaustive_matrix_check()
    two = two_channel_no_localization_check()
    three = three_channel_examples()
    gauge = common_mode_is_physical_change_gauge_check()
    url_count_no_independence_check()

    print("PASS dependency matrices =", exhaustive["matrices"])
    print("PASS shape counts =", exhaustive["by_shape"])
    print(
        "PASS budget t=1,2 detect/correct checks =",
        exhaustive["budget_checks"],
    )
    print(
        "PASS quotient-distance theorem: detect <=t iff d_Q>t; "
        "correct <=t iff d_Q>2t"
    )
    print("PASS two-channel localization no-go =", two)
    print("PASS three-channel examples =", three)
    print("PASS common-mode / physical-change gauge =", gauge)
    print("PASS duplicated dependency path adds no one-fault localization")
    print(
        "RESULT: source independence is a property of the dependency geometry, "
        "not the number of endpoints or channels. Because the true physical "
        "relation bit is unknown, channel effects are observable only modulo "
        "the all-channel vector. A component that affects every channel is "
        "indistinguishable from a physical relation flip. One-fault component "
        "localization requires nonconstant dependency columns that are unique "
        "modulo complement. More generally the relevant distance is the "
        "minimum component-fault weight whose channel effect is constant."
    )


if __name__ == "__main__":
    main()
