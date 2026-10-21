#!/usr/bin/env python3
"""Conditional GTRCM mechanical-boundary toy-model audit.

Exact fractions: fixed-k grammar, event-driven reinforcement, lockout.
Discrete averaged map: mean-field attracting switching boundary.
Seeded stochastic example: illustration only, no persistence guarantee.
No external packages; no ontology or physical GEN claims.
"""
from fractions import Fraction as Q
from itertools import product
from math import inf
import random
import statistics

F = Q(3)
LAM = Q(1, 2)


def spacing(k, force=F, lam=LAM):
    """Minimum zeros since a completed 1 before another completed 1."""
    if k >= force:
        return inf
    residual = Q(1)
    m = 0
    while k * (residual + 1) > force:
        residual *= lam
        m += 1
    return m


def accepts(word, k, force=F, lam=LAM):
    residual = Q(0)
    for event in word:
        if event == "1":
            if k * (residual + 1) > force:
                return False
            residual = Q(1)
        else:
            residual *= lam
    return True


def stiffness_after(n, k0, target, eta):
    return target - (target - k0) * (1 - eta)**n


def partial_stroke(k, residual, force=F):
    return max(Q(0), min(Q(1), force/k - residual))


def fixed_grammar_audit():
    # Each of 3 stiffnesses is tested on every word of length 0..14:
    # 3 * (2**15 - 1) = 98301 words.
    checked = 0
    for k, m in ((Q(9, 5), 1), (Q(11, 5), 2), (Q(5, 2), 3)):
        assert spacing(k) == m
        for length in range(15):
            for sequence in product("01", repeat=length):
                word = "".join(sequence)
                locations = [i for i, symbol in enumerate(word) if symbol == "1"]
                grammar_says_yes = all(
                    second - first - 1 >= m
                    for first, second in zip(locations, locations[1:])
                )
                assert accepts(word, k) == grammar_says_yes, (k, word)
                checked += 1
    assert checked == 98301
    return checked


def feedback_audit():
    p = Q(1, 2)
    eta = Q(1, 100)
    delta = Q(7, 1000)
    kbase = Q(9, 5)
    target = Q(5, 2)
    kc = F / (1 + LAM)
    assert kc == 2

    # Frequency of a completed 1 under iid offered Bernoulli p,
    # frozen m, and all other opportunities counting as 0.
    f1 = p / (1 + p)
    f2 = p / (1 + 2*p)
    assert f1 == Q(1, 3) and f2 == Q(1, 4)
    drift1 = eta*f1*(target-kc) - delta*(kc-kbase)
    drift2 = eta*f2*(target-kc) - delta*(kc-kbase)
    assert drift1 == Q(1, 3750) and drift2 == -Q(3, 20000)
    eq1 = (eta*f1*target+delta*kbase)/(eta*f1+delta)
    eq2 = (eta*f2*target+delta*kbase)/(eta*f2+delta)
    assert eq1 == Q(314, 155) and eq2 == Q(377, 190)
    assert eq1 > kc > eq2
    balancing_frequency = delta*(kc-kbase)/(eta*(target-kc))
    sliding_fraction_m1 = (balancing_frequency-f2)/(f1-f2)
    assert balancing_frequency == Q(7, 25)
    assert sliding_fraction_m1 == Q(9, 25)

    # Piecewise deterministic discrete averaged drift. The model
    # chattering is NOT an exact stochastic or fundamental phase transition.
    k = 1.8
    late = []
    for step in range(200000):
        residual = 1.0
        m = 0
        theta = 3 / k - 1
        assert theta > 0
        while residual > theta:
            residual *= 0.5
            m += 1
        m = max(1, m)
        event_rate = 0.5 / (1 + 0.5*m)
        k += 0.01*event_rate*(2.5-k) - 0.007*(k-1.8)
        if step >= 100000:
            late.append((k, m))
    lo = min(ki for ki, mi in late)
    hi = max(ki for ki, mi in late)
    prop = sum(mi == 1 for ki, mi in late)/len(late)
    assert 1.999 < lo < 2 < hi < 2.001
    assert abs(prop - float(sliding_fraction_m1)) < .01

    # Distinct random-input microscopic model; small learning updates.
    rng = random.Random(20261021)
    k = 1.8
    residual = 0.0
    accepted = 0
    measurements = []
    for step in range(400000):
        success = rng.random() < 0.5 and k*(residual+1) <= 3
        residual = 1.0 if success else 0.5*residual
        k += 0.01*int(success)*(2.5-k) - 0.007*(k-1.8)
        if step >= 100000:
            measurements.append(k)
            accepted += int(success)
    freq = accepted/len(measurements)
    mean_k = statistics.fmean(measurements)
    assert abs(freq - 0.28) < 0.02
    assert abs(mean_k - 2) < 0.03

    return {
        "meanfield_inward_drifts": (str(drift1), str(drift2)),
        "branch_equilibria": (str(eq1), str(eq2)),
        "balanced_rate": str(balancing_frequency),
        "idealized_fraction_m1": str(sliding_fraction_m1),
        "averaged_k_range": (lo, hi),
        "averaged_fraction_m1": prop,
        "seeded_micro_rate": freq,
        "seeded_micro_mean_k": mean_k,
    }


def main():
    fixed_words = fixed_grammar_audit()
    k0, target, eta = Q(9, 5), Q(5, 2), Q(1, 10)
    first_reaches = {}
    for n in range(100):
        k = stiffness_after(n, k0, target, eta)
        m = spacing(k)
        first_reaches.setdefault(m, n)
    assert first_reaches == {1: 0, 2: 4, 3: 19}, first_reaches

    k4 = stiffness_after(4, k0, target, eta)
    k19 = stiffness_after(19, k0, target, eta)
    x4 = partial_stroke(k4, Q(1, 2))
    x19 = partial_stroke(k19, Q(1, 4))
    assert x4 < 1 and partial_stroke(k4, Q(1, 4)) == 1
    assert x19 < 1 and partial_stroke(k19, Q(1, 8)) == 1

    # Adaptive versus static-DFA equivalence counterexample.
    assert spacing(k0) == spacing(stiffness_after(1, k0, target, eta)) == 1
    assert spacing(stiffness_after(3, k0, target, eta)) == 1
    assert spacing(stiffness_after(4, k0, target, eta)) == 2
    assert accepts("01", stiffness_after(3, k0, target, eta))
    assert not accepts("01", stiffness_after(4, k0, target, eta))

    # Target stiffness reaches maximum force: spacing diverges.
    n_m4 = next(n for n in range(100)
                if spacing(stiffness_after(n, k0, F, eta)) >= 4)
    assert n_m4 == 13
    n_lock = next(n for n in range(100)
                  if stiffness_after(n, k0, Q(16, 5), eta) >= F)
    assert n_lock == 19
    assert all(stiffness_after(n, k0, F, eta) < F for n in range(100))

    result = feedback_audit()
    print("exact_grammar_words:", fixed_words)
    print("first_reinforcement_crossings_m_to_n:", first_reaches)
    print("k4_k19:", float(k4), float(k19))
    print("incomplete_strokes:", float(x4), float(x19))
    print("stroke_deficits:", float(1-x4), float(1-x19))
    print("minimum_bounded_readout_error:", float((1-x4)/2), float((1-x19)/2))
    print("finite_reserve_m4_at_success_count:", n_m4)
    print("complete_lockout_when_K=3.2_at_success_count:", n_lock)
    for key, value in result.items():
        print(key+":", value)


if __name__ == "__main__":
    main()
