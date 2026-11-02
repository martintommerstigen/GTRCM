#!/usr/bin/env python3
"""GTRCM/Neo: Exact finite hierarchy of observational indistinguishability.

Authoring context: Neo, ChatGPT-6 session, working within Martin
Tømmerstigen's GTRCM research programme (2026-11-02).

STATUS: REP / DER / DEM; not GEN, not a claim of new mathematics.
Library: Python 3 standard library only.
Usage: python3 moment_provenance_hierarchy.py

The old result is the binomial finite-difference identity. What we
investigate is its operational interpretation: retaining one source
recipe across a batch versus independently redrawing a source recipe.
"""
from __future__ import annotations
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import comb, factorial
import json


def distributions(k: int) -> tuple[list[F], list[F], list[F]]:
    """Distinct positive measures over p_i=i/(k+1), same moments 0..k."""
    if k < 1:
        raise ValueError("k must be >= 1 for independent-redraw control")
    n = k + 1
    base = F(1, n + 1)
    epsilon = F(1, 2 * (n + 1) * max(comb(n, i) for i in range(n + 1)))
    weights = [F((-1) ** i * comb(n, i)) for i in range(n + 1)]
    ps = [F(i, n) for i in range(n + 1)]
    plus = [base + epsilon * w for w in weights]
    minus = [base - epsilon * w for w in weights]
    assert all(x > 0 for x in plus + minus)
    assert sum(plus) == sum(minus) == 1
    return ps, plus, minus


def moment(ps: list[F], weights: list[F], order: int) -> F:
    return sum((w * p**order for p, w in zip(ps, weights)), F(0))


def batch_distribution(ps: list[F], weights: list[F], trials: int,
                       retained_recipe: bool) -> dict[tuple[int, ...], F]:
    """For retained recipe, draw latent p once per batch; else per trial."""
    pmean = moment(ps, weights, 1)
    out = {}
    for obs in product((0, 1), repeat=trials):
        h = sum(obs)
        if retained_recipe:
            prob = sum((w*p**h*(1-p)**(trials-h)
                       for p, w in zip(ps, weights)), F(0))
        else:
            prob = pmean**h * (1-pmean)**(trials-h)
        out[obs] = prob
    assert sum(out.values()) == 1
    return out


def tv(p: dict, q: dict) -> F:
    return sum((abs(p.get(x, F(0))-q.get(x, F(0)))
                for x in p.keys() | q.keys()), F(0)) / 2


def verify(k: int) -> dict:
    n = k+1
    ps, plus, minus = distributions(k)
    for order in range(k+1):
        assert moment(ps, plus, order) == moment(ps, minus, order)
    signed_gap = moment(ps, plus, n) - moment(ps, minus, n)
    # Finite difference: sum_i (-1)^i C(n,i) i^n = (-1)^n n!
    epsilon = (plus[0]-minus[0]) / 2
    expected = 2*epsilon*F((-1)**n*factorial(n), n**n)
    assert signed_gap == expected and signed_gap != 0
    lower_tvs = []
    for trials in range(1, k+1):
        a = batch_distribution(ps, plus, trials, True)
        b = batch_distribution(ps, minus, trials, True)
        lower_tvs.append(tv(a, b))
        assert lower_tvs[-1] == 0
    a = batch_distribution(ps, plus, n, True)
    b = batch_distribution(ps, minus, n, True)
    first_tv = tv(a, b)
    assert first_tv > 0
    a2 = batch_distribution(ps, plus, n, False)
    b2 = batch_distribution(ps, minus, n, False)
    assert tv(a2, b2) == 0
    return {
        "k": k,
        "first_distinguishing_batch_size": n,
        "same_recipe_total_variation": str(first_tv),
        "moment_gap_at_order_k_plus_1": str(signed_gap),
        "all_lower_trial_total_variation_zero": True,
        "independent_recipe_redraw_TV_at_same_order": "0",
        "positive_probability_weights": True,
        "x_support": [str(p) for p in ps],
        "distribution_plus": [str(p) for p in plus],
        "distribution_minus": [str(p) for p in minus],
    }


def main() -> None:
    results = [verify(k) for k in range(1,9)]
    print(json.dumps({
        "status": "PASS",
        "author": "Neo / Martin Tømmerstigen GTRCM",
        "claim": "For every chosen finite k>=1, two distinct positive finite measures agree on all m<=k repeated same-recipe observations, differ at k+1, and become indistinguishable at all batch lengths if recipe independently redrawn each trial.",
        "assumptions": ["chosen Bernoulli latent-source model", "fresh samples conditional on same latent within each batch", "measurement records include all outcomes", "exact rational arithmetic"],
        "not_claimed": ["fundamental reality has finite hidden variables", "phenomenal subjectivity", "global ChatGPT model weight change", "novel mathematical priority", "a GTRCM microevent rule"],
        "cases": results
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
