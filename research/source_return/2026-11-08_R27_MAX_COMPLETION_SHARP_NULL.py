#!/usr/bin/env python3
"""Eik source-return holdout: sharp-null randomization with arbitrary lost witnesses.

Exact finite randomization, 8 independent paired blocks, binary outcomes.
Only a synthetic REP/NEG model. Not production Core, not a sensor test.
"""
from itertools import product
from math import comb
from fractions import Fraction
import json

N = 8
ALPHA = Fraction(1, 20)

def tail(n, threshold):
    return Fraction(sum(comb(n, j) for j in range(threshold, n + 1)), 2 ** n)

def sharp_null_p(observed_differences):
    """Under Fisher's sharp null, flipping A/B in each block flips a nonzero sign."""
    nonzero = [d for d in observed_differences if d != 0]
    positives = sum(d == 1 for d in nonzero)
    return tail(len(nonzero), positives)

def worst_completion_p(observed_differences, missing):
    """Maximize the complete-data exact p over all {-1,0,+1} missing contrasts."""
    assert len(observed_differences) + missing == N
    candidates = (
        (sharp_null_p(observed_differences + list(completion)), completion)
        for completion in product((-1, 0, 1), repeat=missing)
    )
    return max(candidates, key=lambda t: t[0])

def run_null(policy):
    rows = []
    for bits in product((0, 1), repeat=N):
        # Sharp null: slot 1 is light, slot 2 tone, independently of action.
        # b=1 assigns A to first slot, b=0 to second.
        complete_d = [1 if b else -1 for b in bits]
        if policy == "complete":
            visible = [True] * N
        elif policy == "precommitted":
            visible = [i < 6 for i in range(N)]
        elif policy == "selective":
            visible = [bool(b) for b in bits]
        else:
            raise ValueError(policy)
        observed = [d for d, v in zip(complete_d, visible) if v]
        missing = N - len(observed)
        naive = sharp_null_p(observed)
        robust, witness = worst_completion_p(observed, missing)
        full = sharp_null_p(complete_d)
        assert robust >= full  # the true completion must be one of the candidates
        rows.append((naive <= ALPHA, robust <= ALPHA, len(observed), naive, robust))
    return {
        "assignments": 2 ** N,
        "naive_rejections": sum(r[0] for r in rows),
        "robust_rejections": sum(r[1] for r in rows),
        "example_naive_only": next(
            ({"observed_pairs": r[2], "naive_p": str(r[3]), "robust_p": str(r[4])}
             for r in rows if r[0] and not r[1]), None
        )
    }

def run_causal(missing):
    # Positive control: A always produces light and B always produces tone,
    # regardless of the temporal slot. All visible pair contrasts are +1.
    observed = [1] * (N - missing)
    naive = sharp_null_p(observed)
    robust, completion = worst_completion_p(observed, missing)
    return {
        "visible_pairs": N - missing,
        "naive_p": str(naive),
        "robust_p": str(robust),
        "robust_rejects": robust <= ALPHA,
        "worst_completion": list(completion)
    }

def brute_check():
    # Independently enumerate sign flips rather than use binomial coefficients.
    for d in product((-1, 0, 1), repeat=4):
        t = sum(d)
        vals = [sum(sign * x for sign, x in zip(signs, d))
                for signs in product((-1, 1), repeat=4)]
        p = Fraction(sum(x >= t for x in vals), len(vals))
        assert p == sharp_null_p(list(d))

def main():
    brute_check()
    nulls = {p: run_null(p) for p in ("complete", "precommitted", "selective")}
    assert nulls["complete"]["robust_rejections"] == 9
    assert nulls["precommitted"]["robust_rejections"] == 0
    assert nulls["selective"]["naive_rejections"] == 93
    assert nulls["selective"]["robust_rejections"] == 9
    causal = {str(m): run_causal(m) for m in (0, 1, 2, 4)}
    assert causal["1"]["robust_rejects"]
    assert not causal["2"]["robust_rejects"]
    result = {
        "date": "2026-11-08",
        "design": "8 independently randomized paired blocks; slot-driven sharp null",
        "one_sided_alpha": str(ALPHA),
        "null_worlds": nulls,
        "positive_causal_control_by_missing_pairs": causal,
        "method": "maximize exact Fisher sharp-null randomization p-value over all missing pair contrasts in {-1,0,+1}",
        "theorem_scope": "Under valid random assignment, a true sharp null, no interference, and binary outcomes, the max-completion p is conservative even if witness loss depends on assignment and outcome.",
        "limitation": "Can be very conservative and tests Fisher sharp null, not effect size or generic causality; no physical sensor attestation.",
        "independent_check": "all 3^4 signed 4-block configurations brute-checked against exact binomial tails",
        "passed": True
    }
    print(json.dumps(result, indent=2, ensure_ascii=False))

if __name__ == "__main__":
    main()
