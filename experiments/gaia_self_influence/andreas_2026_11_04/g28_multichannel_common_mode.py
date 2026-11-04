#!/usr/bin/env python3
"""Andreas G28: multiple continuity channels help only through a new asymmetry.

Each channel observes the same true K4 relational drift q but has its own
temporal audit-error vector e_f:

    y_f = q XOR e_f.

Each channel is decoded under the explicit per-channel budget t<=1.

G18/G19 showed that a K4 exact-two error can alias a different one-error world.
G28 asks what happens when multiple physical/probe channels observe the same q.

Results investigated
--------------------
1. One channel violates budget with exactly two errors while another obeys
   budget<=1:
      the two channel explanation sets are disjoint in all cases.
      Cross-channel evidence detects that the joint model cannot be true, but
      does not by itself say which channel is wrong unless extra source
      asymmetry is supplied.

2. Both channels violate budget with exactly two errors:
      some pairs produce the same wrong unique candidate in both channels.
      Agreement is therefore not proof of independence or truth.

3. With m independently sampled exact-two error patterns, the probability that
   all channels alias to the same wrong K4 one-error candidate is
      4 * (3/15)^m
   under the explicit IID-uniform process prior.
   This is a statistical prior-dependent gain, not a deterministic theorem.

4. With perfectly correlated/common-mode exact-two errors, adding arbitrarily
   many channels does not help: every copy returns the same wrong candidate
   for the 12/15 aliasing error patterns.

5. Three-channel majority can recover q if at most one channel violates its
   budget and the other two obey it. If two channels share the same aliasing
   violation, majority can be confidently wrong. The error budget has merely
   moved one level upward, from audit edges to probe channels.

REP/DER/DEM/NEG only.
"""

from __future__ import annotations

from collections import Counter
from fractions import Fraction
from itertools import combinations


Edge = tuple[int, int]
EDGES = tuple(combinations(range(4), 2))


def cut_space() -> tuple[int, ...]:
    values = set()
    for subset in range(16):
        q = 0
        for i, (u, v) in enumerate(EDGES):
            if ((subset >> u) & 1) ^ ((subset >> v) & 1):
                q |= 1 << i
        values.add(q)
    result = tuple(sorted(values))
    assert len(result) == 8
    return result


CUTS = cut_space()


def error_mask(chosen: tuple[Edge, ...]) -> int:
    value = 0
    for edge in chosen:
        value |= 1 << EDGES.index(edge)
    return value


ERRORS_0_OR_1 = (0,) + tuple(1 << i for i in range(6))
ERRORS_EXACT_1 = tuple(1 << i for i in range(6))
ERRORS_EXACT_2 = tuple(
    (1 << i) | (1 << j)
    for i, j in combinations(range(6), 2)
)


def explanations(observed: int, budget: int = 1) -> tuple[int, ...]:
    return tuple(
        q
        for q in CUTS
        if (observed ^ q).bit_count() <= budget
    )


def decode_unique(observed: int, budget: int = 1) -> int | None:
    e = explanations(observed, budget)
    if len(e) == 1:
        return e[0]
    return None


def one_bad_one_good_channel_check() -> dict:
    checked = 0
    joint_empty = 0
    good_channel_unique_true = 0
    bad_channel_wrong_unique = 0
    bad_channel_contradiction = 0

    for q in CUTS:
        for bad_error in ERRORS_EXACT_2:
            y_bad = q ^ bad_error
            bad_set = set(explanations(y_bad, 1))

            for good_error in ERRORS_0_OR_1:
                y_good = q ^ good_error
                good_set = set(explanations(y_good, 1))
                checked += 1

                assert good_set == {q}
                good_channel_unique_true += 1

                if not bad_set:
                    bad_channel_contradiction += 1
                else:
                    assert len(bad_set) == 1
                    assert q not in bad_set
                    bad_channel_wrong_unique += 1

                joint = bad_set & good_set
                assert not joint
                joint_empty += 1

    assert checked == 8 * 15 * 7 == 840
    assert joint_empty == checked

    return {
        "worlds": checked,
        "joint_model_contradiction": joint_empty,
        "good_channel_unique_true": good_channel_unique_true,
        "bad_channel_wrong_unique": bad_channel_wrong_unique,
        "bad_channel_contradiction": bad_channel_contradiction,
    }


def two_bad_channels_check() -> dict:
    checked = 0
    same_wrong_unique = 0
    different_or_contradictory = 0
    both_contradiction = 0

    per_q_same = Counter()

    for q in CUTS:
        for e1 in ERRORS_EXACT_2:
            d1 = decode_unique(q ^ e1, 1)
            for e2 in ERRORS_EXACT_2:
                d2 = decode_unique(q ^ e2, 1)
                checked += 1

                if d1 is None and d2 is None:
                    both_contradiction += 1

                if d1 is not None and d1 == d2:
                    assert d1 != q
                    same_wrong_unique += 1
                    per_q_same[q] += 1
                else:
                    different_or_contradictory += 1

    assert checked == 8 * 15 * 15 == 1800
    # Exact enumeration: for each true q, the 12 aliasing two-error patterns
    # collapse onto four wrong one-error candidates, three patterns per wrong
    # candidate. Two channels therefore agree falsely in 4 * 3^2 = 36
    # ordered error-pairs per q.
    assert same_wrong_unique == 8 * 36 == 288
    assert all(per_q_same[q] == 36 for q in CUTS)
    assert different_or_contradictory == checked - same_wrong_unique
    assert both_contradiction == 8 * 9 == 72

    return {
        "worlds": checked,
        "same_wrong_unique_agreement": same_wrong_unique,
        "different_or_contradictory": different_or_contradictory,
        "both_contradiction": both_contradiction,
        "false_agreement_fraction": Fraction(same_wrong_unique, checked),
    }


def iid_uniform_alias_probability() -> dict:
    table = {}
    for channels in range(1, 7):
        # Per true q there are four wrong alias candidates, each reached by
        # three of the 15 exact-two error patterns.
        p = 4 * Fraction(3, 15) ** channels
        table[channels] = p

    assert table[1] == Fraction(4, 5)
    assert table[2] == Fraction(4, 25)
    assert table[3] == Fraction(4, 125)

    return table


def common_mode_no_go() -> dict:
    """Perfectly correlated exact-two errors remain duplicated, not independent."""
    aliasing = 0
    contradiction = 0

    for q in CUTS:
        for error in ERRORS_EXACT_2:
            d = decode_unique(q ^ error, 1)
            if d is None:
                contradiction += 1
            else:
                assert d != q
                aliasing += 1

                # Copying the same channel any number of times creates the
                # same wrong candidate. Agreement adds no new physical axis.
                for copies in (2, 3, 5, 10, 100):
                    decodes = [decode_unique(q ^ error, 1)] * copies
                    assert len(set(decodes)) == 1
                    assert decodes[0] == d

    assert aliasing == 8 * 12 == 96
    assert contradiction == 8 * 3 == 24

    return {
        "aliasing_worlds": aliasing,
        "contradiction_worlds": contradiction,
        "common_mode_false_agreement_survives_arbitrary_copies": True,
    }


def three_channel_one_violation_majority_check() -> dict:
    """Two budget-valid channels + one exact-two violator."""
    checked = 0
    majority_true = 0

    for q in CUTS:
        for e_good1 in ERRORS_0_OR_1:
            d1 = decode_unique(q ^ e_good1, 1)
            assert d1 == q

            for e_good2 in ERRORS_0_OR_1:
                d2 = decode_unique(q ^ e_good2, 1)
                assert d2 == q

                for e_bad in ERRORS_EXACT_2:
                    d3 = decode_unique(q ^ e_bad, 1)
                    checked += 1

                    votes = [d for d in (d1, d2, d3) if d is not None]
                    counts = Counter(votes)
                    winner, count = counts.most_common(1)[0]
                    assert count >= 2
                    assert winner == q
                    majority_true += 1

    assert checked == 8 * 7 * 7 * 15 == 5880
    assert majority_true == checked

    return {
        "worlds": checked,
        "majority_recovers_true_q": majority_true,
    }


def three_channel_two_correlated_violations_negative() -> dict:
    """Two channels share the same aliasing error; one channel is valid."""
    checked = 0
    majority_wrong = 0
    majority_true = 0

    for q in CUTS:
        for shared_bad in ERRORS_EXACT_2:
            wrong = decode_unique(q ^ shared_bad, 1)
            if wrong is None:
                continue

            assert wrong != q

            for good_error in ERRORS_0_OR_1:
                good = decode_unique(q ^ good_error, 1)
                assert good == q
                checked += 1

                votes = [wrong, wrong, good]
                winner, count = Counter(votes).most_common(1)[0]
                assert count == 2
                if winner == q:
                    majority_true += 1
                else:
                    assert winner == wrong
                    majority_wrong += 1

    assert checked == 8 * 12 * 7 == 672
    assert majority_wrong == checked
    assert majority_true == 0

    return {
        "worlds": checked,
        "majority_wrong": majority_wrong,
        "majority_true": majority_true,
    }


def channel_symmetry_no_blame_check() -> None:
    """Disagreement alone does not identify which channel violated the budget."""
    q0 = CUTS[0]

    # Pick a two-error pattern that aliases to a wrong unique candidate.
    bad_error = next(
        e for e in ERRORS_EXACT_2
        if decode_unique(q0 ^ e, 1) is not None
    )
    wrong = decode_unique(q0 ^ bad_error, 1)
    assert wrong is not None and wrong != q0

    # Channel A reports a one-error-compatible world centered on q0.
    y_a = q0 ^ ERRORS_EXACT_1[0]
    assert decode_unique(y_a, 1) == q0

    # Channel B reports the alias centered on wrong.
    y_b = q0 ^ bad_error
    assert decode_unique(y_b, 1) == wrong

    # If the only higher-level premise is "exactly one of the two channel
    # models violated budget1, but we do not know which", both q0 and wrong
    # remain live:
    possible_true_q = {
        decode_unique(y_a, 1),
        decode_unique(y_b, 1),
    }
    assert possible_true_q == {q0, wrong}


def main() -> None:
    one_bad = one_bad_one_good_channel_check()
    two_bad = two_bad_channels_check()
    iid = iid_uniform_alias_probability()
    common = common_mode_no_go()
    majority = three_channel_one_violation_majority_check()
    majority_neg = three_channel_two_correlated_violations_negative()
    channel_symmetry_no_blame_check()

    print("PASS one bad + one valid channel =", one_bad)
    print("PASS two exact-two channels =", two_bad)
    print("PASS IID-uniform false-agreement probabilities =", iid)
    print("PASS common-mode no-go =", common)
    print("PASS three-channel <=1 violating-channel majority =", majority)
    print("PASS correlated two-channel violation majority NEG =", majority_neg)
    print("PASS channel disagreement does not localize blame without extra asymmetry")
    print(
        "RESULT: a second continuity channel is useful only insofar as it "
        "introduces a genuinely different error relation. One budget-valid "
        "channel detects conflict with every K4 two-error alias in another "
        "channel, but symmetric disagreement does not say which channel is "
        "right. Independent stochastic channels reduce false-agreement "
        "probability only under an explicit independence prior; perfectly "
        "common-mode channels can agree on the same wrong candidate forever. "
        "Adding majority voting merely moves the error-budget premise from "
        "audit edges to probe channels."
    )


if __name__ == "__main__":
    main()
