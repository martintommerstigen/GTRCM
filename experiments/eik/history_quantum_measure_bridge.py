#!/usr/bin/env python3
"""Eik 2026-11-03 — exact histories / quantum-measure bridge.

This is an exact rational Gaussian-amplitude demonstration of a known
quantum-measure fact: ordinary amplitude-squared weights can have nonzero
pair interference while the Sorkin third-order interference term is zero.

GTRCM status: REP / DER / DEM.  This is not a derivation of Born's rule,
the complex numbers, a decoherence functional, or nature's microevent law.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import combinations
import json

Gaussian = tuple[F, F]  # (real, imaginary)


def add(*zs: Gaussian) -> Gaussian:
    return sum((z[0] for z in zs), F(0)), sum((z[1] for z in zs), F(0))


def mul(z: Gaussian, w: Gaussian) -> Gaussian:
    a, b = z
    c, d = w
    return a * c - b * d, a * d + b * c


def conj(z: Gaussian) -> Gaussian:
    return z[0], -z[1]


def norm2(z: Gaussian) -> F:
    return mul(conj(z), z)[0]


def amplitude(indices: tuple[int, ...], amplitudes: tuple[Gaussian, ...]) -> Gaussian:
    return add(*(amplitudes[i] for i in indices)) if indices else (F(0), F(0))


def measure(indices: tuple[int, ...], amplitudes: tuple[Gaussian, ...]) -> F:
    return norm2(amplitude(indices, amplitudes))


def i2(i: int, j: int, amplitudes: tuple[Gaussian, ...]) -> F:
    return (
        measure((i, j), amplitudes)
        - measure((i,), amplitudes)
        - measure((j,), amplitudes)
    )


def i3(amplitudes: tuple[Gaussian, ...]) -> F:
    a, b, c = 0, 1, 2
    return (
        measure((a, b, c), amplitudes)
        - measure((a, b), amplitudes)
        - measure((a, c), amplitudes)
        - measure((b, c), amplitudes)
        + measure((a,), amplitudes)
        + measure((b,), amplitudes)
        + measure((c,), amplitudes)
    )


def decoherence(i: int, j: int, amplitudes: tuple[Gaussian, ...]) -> Gaussian:
    """Rank-one decoherence kernel D_ij = conjugate(a_i) a_j."""
    return mul(conj(amplitudes[i]), amplitudes[j])


def quadratic_form(
    coeffs: tuple[Gaussian, ...],
    amplitudes: tuple[Gaussian, ...],
) -> F:
    """z* D z = |sum_i a_i z_i|^2 >= 0, evaluated exactly."""
    combined = add(*(mul(amplitudes[i], coeffs[i]) for i in range(len(amplitudes))))
    return norm2(combined)


def verify() -> dict:
    # Deliberately chosen exact rational Gaussian amplitudes.
    amplitudes: tuple[Gaussian, ...] = (
        (F(1), F(0)),
        (F(1, 2), F(1)),
        (F(-1, 3), F(2, 5)),
    )

    pair_terms = {
        f"I2_{i}{j}": i2(i, j, amplitudes)
        for i, j in combinations(range(3), 2)
    }
    third = i3(amplitudes)

    assert any(value != 0 for value in pair_terms.values())
    assert third == 0

    # Exact strong-positivity samples for the rank-one D kernel.
    coefficient_tests: tuple[tuple[Gaussian, ...], ...] = (
        ((F(1), F(0)), (F(0), F(0)), (F(0), F(0))),
        ((F(1), F(1)), (F(-2), F(1, 2)), (F(3, 7), F(-4, 9))),
        ((F(0), F(1)), (F(1), F(0)), (F(-1), F(-1))),
    )
    q_values = [quadratic_form(z, amplitudes) for z in coefficient_tests]
    assert all(value >= 0 for value in q_values)

    # Hermiticity D_ij = conjugate(D_ji).
    for i in range(3):
        for j in range(3):
            assert decoherence(i, j, amplitudes) == conj(
                decoherence(j, i, amplitudes)
            )

    result = {
        "status": "PASS",
        "amplitudes": [
            {"re": str(z[0]), "im": str(z[1])} for z in amplitudes
        ],
        "pair_interference": {k: str(v) for k, v in pair_terms.items()},
        "third_order_interference_I3": str(third),
        "strong_positivity_sample_quadratic_forms": [str(v) for v in q_values],
        "hermitian_decoherence_kernel": True,
        "interpretation": (
            "Amplitude-squared history weights exhibit pair interference but "
            "satisfy the grade-2 / zero-I3 identity. A positive decoherence "
            "kernel can therefore serve as a mathematical bridge from history "
            "events to a Hilbert representation. The bridge is assumed here, "
            "not generated from GTRCM ontology."
        ),
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
