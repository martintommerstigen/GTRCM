#!/usr/bin/env python3
r"""Eik R50 — quantum collective subjectivity as tomographic span.

Framework ASSUMED
-----------------
Standard complex qubit quantum mechanics and the Born rule.

A qubit density matrix has Bloch form

    rho = (I + rx X + ry Y + rz Z)/2.

Choose exact rational Bloch vector
    (rx,ry,rz) = (1/3,-1/2,1/4),
whose norm squared is 61/144 < 1.

Three physical measurement contexts estimate:
    <X> = rx
    <Y> = ry
    <Z> = rz.

Each context alone spans only {I,P} and is not informationally complete.
Z+X spans rank 3 of the 4-dimensional Hermitian operator space.
Z+X+Y spans rank 4 and determines rho uniquely.
Duplicating Z measurements leaves rank 2.

Crucial caveat
--------------
X,Y,Z are noncommuting sharp observables. The result is tomography across
measurement contexts / repeated preparations, not a simultaneous classical
assignment of pre-existing X,Y,Z values.

Status: standard QM REP / exact linear-algebra DER / DEM / NEG against a
classical hidden-value reading.
"""

from __future__ import annotations
from fractions import Fraction as F
import json

G = tuple[F, F]  # exact Gaussian rational
M2 = tuple[tuple[G, G], tuple[G, G]]

ZERO: G = (F(0), F(0))
ONE: G = (F(1), F(0))
IUNIT: G = (F(0), F(1))


def gadd(a: G, b: G) -> G:
    return a[0] + b[0], a[1] + b[1]


def gsub(a: G, b: G) -> G:
    return a[0] - b[0], a[1] - b[1]


def gmul(a: G, b: G) -> G:
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def gscale(q: F, a: G) -> G:
    return q * a[0], q * a[1]


def madd(A: M2, B: M2) -> M2:
    return tuple(
        tuple(gadd(A[r][c], B[r][c]) for c in range(2))
        for r in range(2)
    )  # type: ignore


def msub(A: M2, B: M2) -> M2:
    return tuple(
        tuple(gsub(A[r][c], B[r][c]) for c in range(2))
        for r in range(2)
    )  # type: ignore


def mscale(q: F, A: M2) -> M2:
    return tuple(
        tuple(gscale(q, A[r][c]) for c in range(2))
        for r in range(2)
    )  # type: ignore


def mmul(A: M2, B: M2) -> M2:
    rows = []
    for r in range(2):
        row = []
        for c in range(2):
            z = ZERO
            for k in range(2):
                z = gadd(z, gmul(A[r][k], B[k][c]))
            row.append(z)
        rows.append(tuple(row))
    return tuple(rows)  # type: ignore


def trace(A: M2) -> G:
    return gadd(A[0][0], A[1][1])


ID: M2 = ((ONE, ZERO), (ZERO, ONE))
X: M2 = ((ZERO, ONE), (ONE, ZERO))
Y: M2 = ((ZERO, (F(0), F(-1))), (IUNIT, ZERO))
Z: M2 = ((ONE, ZERO), (ZERO, (F(-1), F(0))))


def expectation(rho: M2, A: M2) -> F:
    z = trace(mmul(rho, A))
    assert z[1] == 0
    return z[0]


def pauli_coordinates(A: M2) -> tuple[F, F, F, F]:
    coeffs = []
    for P in (ID, X, Y, Z):
        z = trace(mmul(A, P))
        assert z[1] == 0
        coeffs.append(z[0] / 2)
    return tuple(coeffs)  # type: ignore


def rank_rational(rows: list[list[F]]) -> int:
    A = [r[:] for r in rows]
    m = len(A)
    n = len(A[0]) if A else 0
    rank = 0
    col = 0
    while rank < m and col < n:
        pivot = next((r for r in range(rank, m) if A[r][col] != 0), None)
        if pivot is None:
            col += 1
            continue
        A[rank], A[pivot] = A[pivot], A[rank]
        p = A[rank][col]
        A[rank] = [x / p for x in A[rank]]
        for r in range(m):
            if r != rank and A[r][col] != 0:
                factor = A[r][col]
                A[r] = [A[r][j] - factor * A[rank][j] for j in range(n)]
        rank += 1
        col += 1
    return rank


def span_rank(observables):
    rows = [list(pauli_coordinates(ID))]
    rows += [list(pauli_coordinates(A)) for A in observables]
    return rank_rational(rows)


def verify():
    rx, ry, rz = F(1, 3), F(-1, 2), F(1, 4)
    norm2 = rx * rx + ry * ry + rz * rz
    assert norm2 == F(61, 144)
    assert norm2 < 1

    rho = mscale(
        F(1, 2),
        madd(
            ID,
            madd(
                mscale(rx, X),
                madd(mscale(ry, Y), mscale(rz, Z)),
            ),
        ),
    )

    ex = expectation(rho, X)
    ey = expectation(rho, Y)
    ez = expectation(rho, Z)
    assert (ex, ey, ez) == (rx, ry, rz)

    ranks = {
        "Z_only": span_rank((Z,)),
        "Z_duplicate_Z": span_rank((Z, Z)),
        "Z_plus_X": span_rank((Z, X)),
        "Z_plus_X_plus_Y": span_rank((Z, X, Y)),
    }
    assert ranks == {
        "Z_only": 2,
        "Z_duplicate_Z": 2,
        "Z_plus_X": 3,
        "Z_plus_X_plus_Y": 4,
    }

    # Exact reconstruction from the three expectation values.
    reconstructed = mscale(
        F(1, 2),
        madd(
            ID,
            madd(
                mscale(ex, X),
                madd(mscale(ey, Y), mscale(ez, Z)),
            ),
        ),
    )
    assert reconstructed == rho

    # Incompatible sharp contexts: commutators are non-zero.
    comm_XZ = msub(mmul(X, Z), mmul(Z, X))
    comm_XY = msub(mmul(X, Y), mmul(Y, X))
    comm_YZ = msub(mmul(Y, Z), mmul(Z, Y))
    assert comm_XZ != ((ZERO, ZERO), (ZERO, ZERO))
    assert comm_XY != ((ZERO, ZERO), (ZERO, ZERO))
    assert comm_YZ != ((ZERO, ZERO), (ZERO, ZERO))

    result = {
        "status": "PASS",
        "assumed_framework": "standard complex qubit QM + Born rule",
        "bloch_vector": [str(rx), str(ry), str(rz)],
        "bloch_norm_squared": str(norm2),
        "measured_expectations": {
            "X": str(ex),
            "Y": str(ey),
            "Z": str(ez),
        },
        "operator_span_ranks_including_identity": ranks,
        "full_density_matrix_reconstructed_exactly": True,
        "sharp_X_Y_Z_pairwise_noncommuting": True,
        "claim": (
            "Different incompatible quantum measurement contexts can jointly "
            "determine a predictive density operator when their operator spans "
            "are informationally complete. Repeating the same context does not "
            "remove its blind directions."
        ),
        "gtrcm_consequence": (
            "Quantum collective subjectivity should be formulated as consistency "
            "and tomographic sufficiency of context-indexed physical response "
            "channels, not as simultaneous revelation of a context-independent "
            "list of hidden classical values."
        ),
        "not_claimed": [
            "GTRCM has derived quantum mechanics",
            "density matrices are ontological objects",
            "one qubit can be sharply measured in X,Y,Z simultaneously",
            "tomographic completeness solves measurement or consciousness",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
