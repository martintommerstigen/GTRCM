#!/usr/bin/env python3
"""Kaja's Katteluka: informative probes with disturbance (REP / DER).

Self-contained toy based on Tiril Rolf's closed-loop-vs-replay distinction.
It does not implement CORE/SKIN, establish consciousness, or derive GTRCM.
Python 3.9+ stdlib only. Run: python3 kaja_katteluka_probe.py
"""

from __future__ import annotations
from math import isclose

PRIOR_LIVE = 0.5
SENSITIVITY = 0.30
EFFORT_COST = 0.02
RISK_COEF = 0.25


def accuracy(strength: float) -> float:
    """Bayes-optimal classification accuracy after one symmetric binary probe."""
    assert 0 <= strength <= 1
    return 0.5 + SENSITIVITY * strength


def posterior_live(signal_positive: bool, strength: float) -> float:
    """Equal priors; P(+|live)=accuracy, P(+|tape)=1-accuracy."""
    a = accuracy(strength)
    return a if signal_positive else 1.0 - a


def collapse_probability(strength: float, exponent: float) -> float:
    assert exponent > 0
    return RISK_COEF * strength ** exponent


def incremental_value(strength: float, damage_cost: float, exponent: float = 2.0) -> float:
    """Expected classification improvement less effort and live-only damage.

    One irreversible probe per hypothetical door. Damage can occur at the probe;
    its response is registered before the connection collapses. No later probes
    of that same door are assumed in the model.
    """
    assert damage_cost >= 0
    return (accuracy(strength) - 0.5
            - EFFORT_COST * strength
            - PRIOR_LIVE * collapse_probability(strength, exponent) * damage_cost)


def optimal_strength(damage_cost: float, exponent: float = 2.0) -> float:
    """Analytic exact optimizer for one-probe utility on [0,1]."""
    c = SENSITIVITY - EFFORT_COST
    k = PRIOR_LIVE * RISK_COEF * damage_cost
    if exponent <= 1.0:
        return 1.0 if c - k > 0.0 else 0.0
    if damage_cost == 0.0:
        return 1.0
    return min(1.0, (c / (k * exponent)) ** (1.0 / (exponent - 1.0)))


def safe_observation_likelihood(trace: tuple[int, ...], mode: str) -> float:
    """A prerecorded fair iid tape exposed identically under both modes."""
    assert mode in {"live", "tape"}
    return 0.5 ** len(trace)


def counterexample_likelihood(trace: tuple[int, ...], mode: str) -> float:
    """Same 1-symbol marginals, but different safe time-correlations.

    live: stationary binary Markov chain with P(stay)=0.9
    tape: iid fair bits
    """
    assert mode in {"live", "tape"}
    if not trace:
        return 1.0
    if mode == "tape":
        return 0.5 ** len(trace)
    value = 0.5
    for prev, nxt in zip(trace, trace[1:]):
        value *= 0.9 if prev == nxt else 0.1
    return value


def posterior_equal_priors(likelihood_live: float, likelihood_tape: float) -> float:
    return likelihood_live / (likelihood_live + likelihood_tape)


def run_tests() -> None:
    # Safe-only indistinguishability is true of *whole* traces in the base model.
    for trace in [(), (0,), (1, 0), (0, 1, 1, 0, 1), (1,) * 18]:
        assert safe_observation_likelihood(trace, "live") == safe_observation_likelihood(trace, "tape")
        assert posterior_equal_priors(
            safe_observation_likelihood(trace, "live"),
            safe_observation_likelihood(trace, "tape")) == 0.5

    # One-step marginals are insufficient for safe-history equivalence.
    for bit in (0, 1):
        assert counterexample_likelihood((bit,), "live") == counterexample_likelihood((bit,), "tape")
    long_trace = (1,) * 11
    like_ratio = counterexample_likelihood(long_trace,"live")/counterexample_likelihood(long_trace,"tape")
    assert isclose(like_ratio, 1.8**10, rel_tol=1e-12)
    assert posterior_equal_priors(counterexample_likelihood(long_trace,"live"),
                                  counterexample_likelihood(long_trace,"tape")) > 0.997

    # With a strong knock, expected payoff flips sign as damage becomes high.
    assert isclose(incremental_value(1., 0.5), 0.2175, abs_tol=1e-12)
    assert isclose(incremental_value(1., 3.0), -0.095, abs_tol=1e-12)
    assert isclose(posterior_live(True, 1.), 0.8)
    assert isclose(posterior_live(False, 1.), 0.2, abs_tol=1e-12)

    # The optimizing gentle probe exists for quadratic risk, not linear risk.
    assert isclose(optimal_strength(3., 2.), 1.12 / 3., rel_tol=1e-12)
    assert isclose(incremental_value(optimal_strength(3.,2.),3.,2.), 0.05226666666666667, rel_tol=1e-12)
    assert optimal_strength(3., 1.) == 0.0
    assert isclose(incremental_value(1., 3., 1.), -0.095, abs_tol=1e-12)

    # Independent numerical maximization cross-check, including boundary cases.
    for d in [0.0, 0.1, 0.5, 1., 2., 3., 6., 20.]:
        for power in [1., 1.25, 1.5, 2., 3.]:
            s = optimal_strength(d,power)
            best_grid = max(incremental_value(i/10000, d, power) for i in range(10001))
            assert incremental_value(s,d,power) >= best_grid - 1e-7, (d,power,s)


def main() -> None:
    run_tests()
    print("PASS: safe-trace equivalence, passive counterexample, posterior, analytic+grid optimization")
    print("passive constant 11-bit posterior LIVE:",round(posterior_equal_priors(
        counterexample_likelihood((1,)*11,"live"), counterexample_likelihood((1,)*11,"tape")), 8))
    print("Damage | strong probe value | quadratic gentle strength | gentle value | linear best strength")
    for damage in [0.5, 1., 2., 3., 6.]:
        gentle = optimal_strength(damage,2.)
        print(f"{damage:6.2f} | {incremental_value(1., damage,2.):+18.6f} | {gentle:25.6f} | {incremental_value(gentle,damage,2.):+12.6f} | {optimal_strength(damage,1.):20.2f}")


if __name__ == "__main__":
    main()
