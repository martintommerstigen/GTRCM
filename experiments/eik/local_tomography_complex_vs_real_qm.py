#!/usr/bin/env python3
r"""Eik R51 — local tomography: complex QM bridge and GTRCM warning.

Known mathematical contrast
----------------------------
For one rebit (real 2D Hilbert space), real symmetric operators are spanned by
    {I, X, Z}
so the local operator-space dimension is 3.

For two rebits, real symmetric 4x4 operators have dimension
    4*5/2 = 10.

Products of local real-symmetric bases span only
    3*3 = 9
dimensions.

The missing global direction can be represented by Y⊗Y. Although Y itself is
imaginary and not a real-rebit observable, Y⊗Y is a REAL SYMMETRIC 4x4 matrix.

Construct two valid real density matrices
    rho_plus  = (I4 + alpha Y⊗Y)/4
    rho_minus = (I4 - alpha Y⊗Y)/4
with alpha=1/2.

They have identical expectation values for EVERY product observable from
{I,X,Z}⊗{I,X,Z}, but opposite expectation of Y⊗Y.

In standard complex two-qubit QM, the local basis {I,X,Y,Z} has 4*4=16 product
operators and spans the full Hermitian operator space: local tomography holds.

Interpretation
--------------
If one ADDS the physical principle that all composite-state distinctions must
be recoverable from sufficiently rich local measurement statistics, this
favours complex QM over real QM.

But GTRCM cannot simply assume that principle: its scale ontology explicitly
allows globally constitutive differences that a chosen local repertoire does
not individuate.

Status: known quantum/GPT mathematics / exact DER / DEM / OPEN principle.
"""

from __future__ import annotations
from fractions import Fraction as F
import json

# Exact complex rational number (real,imag)
G = tuple[F, F]
Mat = tuple[tuple[G, ...], ...]

ZERO: G = (F(0), F(0))
ONE: G = (F(1), F(0))
IUNIT: G = (F(0), F(1))


def gadd(a: G, b: G) -> G:
    return a[0] + b[0], a[1] + b[1]


def gmul(a: G, b: G) -> G:
    return a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]


def gscale(q: F, a: G) -> G:
    return q * a[0], q * a[1]


def madd(A: Mat, B: Mat) -> Mat:
    return tuple(
        tuple(gadd(A[i][j], B[i][j]) for j in range(len(A[0])))
        for i in range(len(A))
    )


def mscale(q: F, A: Mat) -> Mat:
    return tuple(
        tuple(gscale(q, A[i][j]) for j in range(len(A[0])))
        for i in range(len(A))
    )


def mmul(A: Mat, B: Mat) -> Mat:
    out = []
    for i in range(len(A)):
        row = []
        for j in range(len(B[0])):
            z = ZERO
            for k in range(len(B)):
                z = gadd(z, gmul(A[i][k], B[k][j]))
            row.append(z)
        out.append(tuple(row))
    return tuple(out)


def trace(A: Mat) -> G:
    z = ZERO
    for i in range(len(A)):
        z = gadd(z, A[i][i])
    return z


def kron(A: Mat, B: Mat) -> Mat:
    rows = []
    for ia in range(len(A)):
        for ib in range(len(B)):
            row = []
            for ja in range(len(A[0])):
                for jb in range(len(B[0])):
                    row.append(gmul(A[ia][ja], B[ib][jb]))
            rows.append(tuple(row))
    return tuple(rows)


I2: Mat = ((ONE, ZERO), (ZERO, ONE))
X: Mat = ((ZERO, ONE), (ONE, ZERO))
Y: Mat = ((ZERO, (F(0), F(-1))), (IUNIT, ZERO))
Z: Mat = ((ONE, ZERO), (ZERO, (F(-1), F(0))))

I4 = kron(I2, I2)
YY = kron(Y, Y)


def inner(A: Mat, B: Mat) -> F:
    """Hilbert-Schmidt inner product Tr(A B), real for matrices used here."""
    z = trace(mmul(A, B))
    assert z[1] == 0
    return z[0]


def flatten_real(A: Mat) -> list[F]:
    # All matrices tested for rank here are Hermitian bases; use real+imag
    # coordinates to support the complex case exactly.
    out = []
    for row in A:
        for re, im in row:
            out.extend((re, im))
    return out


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


def expectation(rho: Mat, O: Mat) -> F:
    z = trace(mmul(rho, O))
    assert z[1] == 0
    return z[0]


def verify():
    real_local = (I2, X, Z)
    real_products = tuple(kron(A, B) for A in real_local for B in real_local)
    complex_local = (I2, X, Y, Z)
    complex_products = tuple(kron(A, B) for A in complex_local for B in complex_local)

    rank_real_products = rank_rational([flatten_real(A) for A in real_products])
    rank_complex_products = rank_rational([flatten_real(A) for A in complex_products])

    assert rank_real_products == 9
    assert rank_complex_products == 16

    # YY is real symmetric even though local Y is imaginary.
    assert all(entry[1] == 0 for row in YY for entry in row)
    assert all(YY[i][j] == YY[j][i] for i in range(4) for j in range(4))

    # Orthogonal to every local real product observable.
    assert all(inner(YY, O) == 0 for O in real_products)

    alpha = F(1, 2)
    rho_plus = mscale(F(1, 4), madd(I4, mscale(alpha, YY)))
    rho_minus = mscale(F(1, 4), madd(I4, mscale(-alpha, YY)))

    # Same complete local-rebit product statistics.
    local_stats_plus = tuple(expectation(rho_plus, O) for O in real_products)
    local_stats_minus = tuple(expectation(rho_minus, O) for O in real_products)
    assert local_stats_plus == local_stats_minus

    # Different global YY response.
    yy_plus = expectation(rho_plus, YY)
    yy_minus = expectation(rho_minus, YY)
    assert yy_plus == F(1, 2)
    assert yy_minus == F(-1, 2)

    # Positivity: YY^2=I and rho eigenvalues are (1±alpha)/4.
    assert mmul(YY, YY) == I4
    eig_hi = (F(1) + alpha) / 4
    eig_lo = (F(1) - alpha) / 4
    assert eig_hi == F(3, 8)
    assert eig_lo == F(1, 8)
    assert eig_lo >= 0

    result = {
        "status": "PASS",
        "single_rebit_real_symmetric_dimension": 3,
        "two_rebit_global_real_symmetric_dimension": 10,
        "local_rebit_product_span_rank": rank_real_products,
        "missing_real_global_dimensions": 10 - rank_real_products,
        "complex_two_qubit_local_product_span_rank": rank_complex_products,
        "complex_two_qubit_hermitian_dimension": 16,
        "rho_plus_minus_positive_eigenvalues": [str(eig_lo), str(eig_hi)],
        "all_local_rebit_product_statistics_equal": True,
        "global_YY_expectations": {
            "rho_plus": str(yy_plus),
            "rho_minus": str(yy_minus),
        },
        "claim": (
            "Real two-qubit/rebit theory contains a global degree of freedom "
            "invisible to all products of local real observables, whereas "
            "standard complex two-qubit QM is locally tomographic at the "
            "operator-span level."
        ),
        "gtrcm_consequence": (
            "A postulate that sufficiently rich local embedded perspectives "
            "jointly determine every composite distinction would push toward "
            "complex locally-tomographic quantum theory. GTRCM must not adopt "
            "this postulate merely for convenience, because its own scale logic "
            "allows globally real differences that local individuations miss."
        ),
        "open_test": (
            "Determine whether local tomography can be generated from a deeper "
            "GTRCM requirement such as provenance-correctable composition, "
            "rather than assumed. If not, complex QM remains underived."
        ),
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
