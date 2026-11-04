#!/usr/bin/env python3
"""Egil R15: relativity of observed phase statistics, NOT particles/primitive time.

Model: sampled phase winding (a CHOSEN cyclic representation) and an
observation channel that groups 120 phase sectors into 12 categories.
No randomness is used. Frequencies and bins are external model assumptions.

Run: python3 experiments/egil/egil_r15_relative_phase_observer.py
"""
from collections import Counter
from math import log2, pi, sin
import json


def entropy_counts(counts):
    n = sum(counts.values())
    return -sum((c / n) * log2(c / n) for c in counts.values() if c)


def cyclic_statistics(k, sectors=120, bins=12):
    assert sectors % bins == 0
    phase = [(i * k) % sectors for i in range(sectors)]
    sequence = [p // (sectors // bins) for p in phase]
    marginals = Counter(sequence)
    ordered = Counter(zip(sequence, sequence[1:] + sequence[:1]))
    starts = Counter(a for a, b in ordered.elements())
    h_conditional = -sum(
        (c / len(sequence)) * log2(c / starts[a])
        for (a, b), c in ordered.items()
    )
    return {
        "k": k,
        "cycles_per_observer_step": f"{k}/{sectors}",
        "distinct_record_categories": len(marginals),
        "marginal_entropy_bits": round(entropy_counts(marginals), 12),
        "one_step_conditional_entropy_bits": round(h_conditional, 12),
        "first_12_records": sequence[:12],
        "all_dynamics_deterministic": True,
    }


def window_response(cycles_per_window):
    """Absolute amplitude response of a rectangular integration window."""
    if cycles_per_window == 0:
        return 1.0
    x = pi * cycles_per_window
    return abs(sin(x) / x)


def main():
    cases = [0, 1, 7, 10, 12, 60, 120, 121, 127]
    rows = [cyclic_statistics(k) for k in cases]
    by_k = {r["k"]: r for r in rows}
    for k in (1, 7, 10):
        assert by_k[k]["distinct_record_categories"] == 12
        assert by_k[k]["marginal_entropy_bits"] == round(log2(12), 12)
    assert by_k[1]["one_step_conditional_entropy_bits"] != by_k[7]["one_step_conditional_entropy_bits"]
    assert by_k[10]["one_step_conditional_entropy_bits"] == 0
    assert by_k[60]["distinct_record_categories"] == 2
    assert by_k[120]["distinct_record_categories"] == 1
    assert by_k[1]["first_12_records"] == by_k[121]["first_12_records"]
    assert by_k[1]["first_12_records"] == by_k[121]["first_12_records"]
    assert all(by_k[1][field] == by_k[121][field] for field in
               ("distinct_record_categories", "marginal_entropy_bits",
                "one_step_conditional_entropy_bits"))
    assert all(by_k[7][field] == by_k[127][field] for field in
               ("distinct_record_categories", "marginal_entropy_bits",
                "one_step_conditional_entropy_bits"))
    assert window_response(0.1) > 0.98
    assert abs(window_response(0.5) - 2/pi) < 1e-14
    assert window_response(1) < 1e-14
    assert window_response(2) < 1e-14
    result = {
        "status": "PASS",
        "observation_cases": rows,
        "rectangular_window_amplitudes": {
            str(x): round(window_response(x), 12)
            for x in (0, 0.1, 0.5, 1, 2, 10)
        },
        "theorem": "The same deterministic phase evolution can yield different recorded distributions and temporal predictabilities at different relative phase increments and observation channels.",
        "no_go": "Relative rate alone cannot select a unique probability law or monotonic statisticality; phase-locking and aliasing are counterexamples.",
        "limits": "Pre-given ring, sector labels, cyclic step, sampling and clock; no fundamental phase rule, density measure, observer embodiment or quantum Born derived."
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
