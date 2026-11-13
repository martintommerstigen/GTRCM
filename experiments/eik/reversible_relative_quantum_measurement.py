#!/usr/bin/env python3
"""Eik R7 — reversible quantum measurement and relative records.

Exact density-matrix calculation in standard qubit quantum mechanics.

Initial:
    source = |+>
    apparatus = |0>

Unitary CNOT(source -> apparatus):
    |+>|0> -> (|00> + |11>)/sqrt(2)

The global state remains pure and no collapse map is applied.  Relative to
apparatus record 0, the conditional source state is |0>; relative to record 1,
it is |1>.  Applying the same CNOT again returns exactly to |+>|0>.

This shows only a standard no-collapse / relative-state representation.
Hilbert space, unitary dynamics, projectors, and Born conditioning are assumed.
It does NOT derive quantum mechanics, Born's rule, or phenomenal experience.
"""

from __future__ import annotations

from fractions import Fraction as F
import json

Q = F
Matrix = list[list[Q]]


def zeros(n: int, m: int) -> Matrix:
    return [[Q(0) for _ in range(m)] for _ in range(n)]


def matmul(a: Matrix, b: Matrix) -> Matrix:
    out = zeros(len(a), len(b[0]))
    for i in range(len(a)):
        for k in range(len(b)):
            if a[i][k] == 0:
                continue
            for j in range(len(b[0])):
                out[i][j] += a[i][k] * b[k][j]
    return out


def transpose(a: Matrix) -> Matrix:
    return [list(row) for row in zip(*a)]


def trace(a: Matrix) -> Q:
    return sum((a[i][i] for i in range(len(a))), Q(0))


# Basis: |00>, |01>, |10>, |11>.
CNOT: Matrix = [
    [Q(1), Q(0), Q(0), Q(0)],
    [Q(0), Q(1), Q(0), Q(0)],
    [Q(0), Q(0), Q(0), Q(1)],
    [Q(0), Q(0), Q(1), Q(0)],
]


# |+0><+0| without irrational amplitudes: exact density matrix.
RHO_INITIAL: Matrix = [
    [Q(1, 2), Q(0), Q(1, 2), Q(0)],
    [Q(0), Q(0), Q(0), Q(0)],
    [Q(1, 2), Q(0), Q(1, 2), Q(0)],
    [Q(0), Q(0), Q(0), Q(0)],
]


def conjugate_by_unitary(rho: Matrix, u: Matrix) -> Matrix:
    # All matrices here are real, so U^dagger = U^T.
    return matmul(matmul(u, rho), transpose(u))


def partial_trace_source(rho: Matrix) -> Matrix:
    """Trace out first qubit; return apparatus density matrix."""
    out = zeros(2, 2)
    for s in range(2):
        for a in range(2):
            for b in range(2):
                out[a][b] += rho[2 * s + a][2 * s + b]
    return out


def partial_trace_apparatus(rho: Matrix) -> Matrix:
    """Trace out second qubit; return source density matrix."""
    out = zeros(2, 2)
    for a in range(2):
        for s in range(2):
            for t in range(2):
                out[s][t] += rho[2 * s + a][2 * t + a]
    return out


def conditional_source(rho: Matrix, apparatus_value: int) -> tuple[Q, Matrix]:
    """Born-conditioned source state for an apparatus computational record."""
    block = zeros(2, 2)
    a = apparatus_value
    for s in range(2):
        for t in range(2):
            block[s][t] = rho[2 * s + a][2 * t + a]
    probability = trace(block)
    assert probability > 0
    normalized = [
        [entry / probability for entry in row]
        for row in block
    ]
    return probability, normalized


def purity(rho: Matrix) -> Q:
    return trace(matmul(rho, rho))


def as_strings(a: Matrix) -> list[list[str]]:
    return [[str(x) for x in row] for row in a]


def verify() -> dict:
    assert matmul(CNOT, CNOT) == [
        [Q(1), Q(0), Q(0), Q(0)],
        [Q(0), Q(1), Q(0), Q(0)],
        [Q(0), Q(0), Q(1), Q(0)],
        [Q(0), Q(0), Q(0), Q(1)],
    ]
    assert trace(RHO_INITIAL) == 1
    assert purity(RHO_INITIAL) == 1

    rho_entangled = conjugate_by_unitary(RHO_INITIAL, CNOT)

    expected_bell: Matrix = [
        [Q(1, 2), Q(0), Q(0), Q(1, 2)],
        [Q(0), Q(0), Q(0), Q(0)],
        [Q(0), Q(0), Q(0), Q(0)],
        [Q(1, 2), Q(0), Q(0), Q(1, 2)],
    ]
    assert rho_entangled == expected_bell
    assert trace(rho_entangled) == 1
    assert purity(rho_entangled) == 1

    rho_source = partial_trace_apparatus(rho_entangled)
    rho_apparatus = partial_trace_source(rho_entangled)
    maximally_mixed: Matrix = [
        [Q(1, 2), Q(0)],
        [Q(0), Q(1, 2)],
    ]
    assert rho_source == maximally_mixed
    assert rho_apparatus == maximally_mixed

    p0, source_given_a0 = conditional_source(rho_entangled, 0)
    p1, source_given_a1 = conditional_source(rho_entangled, 1)
    assert p0 == p1 == Q(1, 2)
    assert source_given_a0 == [[Q(1), Q(0)], [Q(0), Q(0)]]
    assert source_given_a1 == [[Q(0), Q(0)], [Q(0), Q(1)]]

    # Perfect physical record correlation.
    p_equal = rho_entangled[0][0] + rho_entangled[3][3]
    assert p_equal == 1

    # No fundamental irreversibility in this isolated idealized measurement.
    rho_recovered = conjugate_by_unitary(rho_entangled, CNOT)
    assert rho_recovered == RHO_INITIAL

    result = {
        "status": "PASS",
        "assumed_framework": (
            "standard complex qubit quantum mechanics, unitary CNOT, "
            "projective conditioning, Born rule"
        ),
        "initial_global_purity": str(purity(RHO_INITIAL)),
        "post_measurement_global_purity": str(purity(rho_entangled)),
        "post_measurement_source_reduced": as_strings(rho_source),
        "post_measurement_apparatus_reduced": as_strings(rho_apparatus),
        "conditional_records": {
            "apparatus_0": {
                "probability": str(p0),
                "source_state": as_strings(source_given_a0),
            },
            "apparatus_1": {
                "probability": str(p1),
                "source_state": as_strings(source_given_a1),
            },
        },
        "probability_source_equals_record": str(p_equal),
        "second_cnot_recovers_initial_global_state": rho_recovered == RHO_INITIAL,
        "claim": (
            "Within assumed unitary quantum mechanics, an interaction can "
            "create definite source-record correlations relative to each "
            "apparatus record while the global state remains one pure "
            "entangled state. No additional collapse operation is needed for "
            "the correlation structure, and the idealized measurement can be "
            "reversed exactly."
        ),
        "not_claimed": [
            "derivation of Hilbert space or unitary dynamics",
            "derivation of Born rule",
            "proof that nature is Everettian or relational",
            "proof that no collapse exists",
            "phenomenal experience",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
