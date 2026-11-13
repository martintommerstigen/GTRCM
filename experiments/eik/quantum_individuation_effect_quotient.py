#!/usr/bin/env python3
"""Eik 2026-11-03 — exact quantum operational individuation quotient.

Demonstrates the E1 idea inside standard qubit quantum mechanics:
states can be identical for one physically available measurement repertoire
and become distinguishable when the repertoire is enlarged.

Status: REP / DER / DEM.  Standard quantum theory is ASSUMED here.
This does not derive Hilbert space, Born's rule, or phenomenal experience.
Standard library only; exact Gaussian rationals.
"""

from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations
import json

G = tuple[F, F]  # exact Gaussian rational: (re, im)
M2 = tuple[tuple[G, G], tuple[G, G]]


def gadd(a: G, b: G) -> G:
    return a[0] + b[0], a[1] + b[1]


def gmul(a: G, b: G) -> G:
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def gconj(a: G) -> G:
    return a[0], -a[1]


def gscale(q: F, a: G) -> G:
    return q * a[0], q * a[1]


ZERO: G = (F(0), F(0))
ONE: G = (F(1), F(0))
I: G = (F(0), F(1))


def madd(A: M2, B: M2) -> M2:
    return tuple(
        tuple(gadd(A[r][c], B[r][c]) for c in range(2))
        for r in range(2)
    )  # type: ignore


def mscale(q: F, A: M2) -> M2:
    return tuple(
        tuple(gscale(q, A[r][c]) for c in range(2))
        for r in range(2)
    )  # type: ignore


def mmul(A: M2, B: M2) -> M2:
    out = []
    for r in range(2):
        row = []
        for c in range(2):
            z = ZERO
            for k in range(2):
                z = gadd(z, gmul(A[r][k], B[k][c]))
            row.append(z)
        out.append(tuple(row))
    return tuple(out)  # type: ignore


def trace(A: M2) -> G:
    return gadd(A[0][0], A[1][1])


ID: M2 = ((ONE, ZERO), (ZERO, ONE))
X: M2 = ((ZERO, ONE), (ONE, ZERO))
Y: M2 = ((ZERO, (F(0), F(-1))), (I, ZERO))
Z: M2 = ((ONE, ZERO), (ZERO, (F(-1), F(0))))


def projector_plus(P: M2) -> M2:
    return mscale(F(1, 2), madd(ID, P))


PZ = projector_plus(Z)
PX = projector_plus(X)
PY = projector_plus(Y)


# Pure Bloch +X, +Y, -X states.
RHO_XP = PX
RHO_YP = PY
RHO_XM = mscale(F(1, 2), madd(ID, mscale(F(-1), X)))

STATES = {
    "+X": RHO_XP,
    "+Y": RHO_YP,
    "-X": RHO_XM,
}


def born(rho: M2, effect: M2) -> F:
    z = trace(mmul(rho, effect))
    assert z[1] == 0
    return z[0]


def signature(rho: M2, effects: tuple[M2, ...]) -> tuple[F, ...]:
    return tuple(born(rho, E) for E in effects)


def number_of_operational_classes(effects: tuple[M2, ...]) -> int:
    return len({signature(rho, effects) for rho in STATES.values()})


def pauli_coordinates(A: M2) -> tuple[F, F, F, F]:
    """Exact coefficients A = a0 I + ax X + ay Y + az Z."""
    coeffs = []
    for P in (ID, X, Y, Z):
        z = trace(mmul(A, P))
        assert z[1] == 0
        coeffs.append(z[0] / 2)
    return tuple(coeffs)  # type: ignore


def rank_rational(rows: list[list[F]]) -> int:
    A = [row[:] for row in rows]
    if not A:
        return 0
    m, n = len(A), len(A[0])
    rank = 0
    c = 0
    while rank < m and c < n:
        pivot = next((r for r in range(rank, m) if A[r][c] != 0), None)
        if pivot is None:
            c += 1
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        p = A[rank][c]
        A[rank] = [x / p for x in A[rank]]
        for r in range(m):
            if r != rank and A[r][c] != 0:
                f = A[r][c]
                A[r] = [A[r][j] - f * A[rank][j] for j in range(n)]
        rank += 1
        c += 1
    return rank


def effect_span_rank(effects: tuple[M2, ...]) -> int:
    # Measurement always includes the identity normalization effect.
    rows = [list(pauli_coordinates(ID))]
    rows.extend(list(pauli_coordinates(E)) for E in effects)
    return rank_rational(rows)


def verify() -> dict:
    repertoires = {
        "Z_only": (PZ,),
        "Z_plus_X": (PZ, PX),
        "Z_plus_X_plus_Y": (PZ, PX, PY),
    }

    data = {}
    for name, effects in repertoires.items():
        sigs = {label: [str(x) for x in signature(rho, effects)]
                for label, rho in STATES.items()}
        data[name] = {
            "state_response_signatures": sigs,
            "operational_classes_among_three_states":
                number_of_operational_classes(effects),
            "hermitian_effect_span_rank_including_identity":
                effect_span_rank(effects),
        }

    assert data["Z_only"]["operational_classes_among_three_states"] == 1
    assert data["Z_only"]["hermitian_effect_span_rank_including_identity"] == 2

    assert data["Z_plus_X"]["operational_classes_among_three_states"] == 3
    assert data["Z_plus_X"]["hermitian_effect_span_rank_including_identity"] == 3

    assert data["Z_plus_X_plus_Y"]["operational_classes_among_three_states"] == 3
    assert data["Z_plus_X_plus_Y"]["hermitian_effect_span_rank_including_identity"] == 4

    # Full I,X,Y,Z span is informationally complete for a qubit.
    assert effect_span_rank((PZ, PX, PY)) == 4

    result = {
        "status": "PASS",
        "assumed_framework": "standard complex qubit quantum mechanics + Born rule",
        "repertoires": data,
        "interpretation": (
            "The underlying qubit state space is unchanged. What counts as the "
            "exact state for the embedded observer depends on the effects that "
            "observer can physically implement. Enlarging the effect repertoire "
            "refines operational equivalence; I,X,Y,Z span gives complete qubit "
            "tomography."
        ),
        "not_claimed": [
            "derivation of quantum theory",
            "derivation of Born rule",
            "phenomenal subjectivity",
            "fundamental qubit ontology",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
