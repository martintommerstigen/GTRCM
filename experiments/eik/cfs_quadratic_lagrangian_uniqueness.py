#!/usr/bin/env python3
"""Eik R8 — conditional uniqueness of the CFS spectral Lagrangian.

Let m=2n and let a_i=|lambda_i| be the non-negative moduli of the relevant
eigenvalues of xy.

Consider ONLY the restricted ansatz:
  1. Q(a) is a real homogeneous quadratic form;
  2. Q is invariant under every permutation of the m spectral channels;
  3. Q(c,c,...,c)=0 for all c (equal-modulus / selectively indifferent line);
  4. Q is non-negative and is non-zero away from that line.

Then permutation invariance forces the quadratic-form matrix to have one
constant diagonal entry d and one constant off-diagonal entry o.  Condition 3
forces d+(m-1)o=0.  Therefore, up to an overall positive scale,

    Q(a) = sum_i a_i^2 - (1/m) (sum_i a_i)^2
         = (1/(2m)) sum_{i,j} (a_i-a_j)^2.

For m=2n this is exactly the CFS spectral Lagrangian

    |(xy)^2| - (1/(2n)) |xy|^2.

This is elementary linear algebra, not a claim of new mathematical priority.
It is a CONDITIONAL derivation: the spectral-modulus, quadratic, pairwise,
permutation-invariant and equal-modulus-indifference premises are not
generated from GTRCM here.
"""

from __future__ import annotations

from fractions import Fraction as F
from itertools import permutations, product
import json


def canonical_matrix(m: int) -> list[list[F]]:
    """Matrix of Q=sum x_i^2-(sum x_i)^2/m."""
    return [
        [
            (F(1) if i == j else F(0)) - F(1, m)
            for j in range(m)
        ]
        for i in range(m)
    ]


def q_matrix(x: tuple[F, ...], matrix: list[list[F]]) -> F:
    return sum(
        (
            x[i] * matrix[i][j] * x[j]
            for i in range(len(x))
            for j in range(len(x))
        ),
        F(0),
    )


def q_cfs(x: tuple[F, ...]) -> F:
    m = len(x)
    return sum((v * v for v in x), F(0)) - F(1, m) * sum(x, F(0)) ** 2


def q_pairwise(x: tuple[F, ...]) -> F:
    m = len(x)
    return F(1, 2 * m) * sum(
        ((x[i] - x[j]) ** 2 for i in range(m) for j in range(m)),
        F(0),
    )


def derive_off_diagonal(m: int, diagonal: F = F(1)) -> F:
    """Equal-modulus null line: d+(m-1)o=0."""
    return -diagonal / F(m - 1)


def verify_m(m: int) -> dict:
    assert m >= 2

    d = F(1)
    o = derive_off_diagonal(m, d)
    # Matrix from the most general permutation-invariant quadratic form
    # after imposing the equal-modulus null condition.
    raw = [[d if i == j else o for j in range(m)] for i in range(m)]

    # Its transverse eigenvalue is d-o = m/(m-1).  Rescale so transverse
    # eigenvalue is one; this must equal I-J/m.
    scale = F(m - 1, m)
    normalized = [[scale * entry for entry in row] for row in raw]
    canonical = canonical_matrix(m)
    assert normalized == canonical

    # Exact test vectors; exhaustive ternary grid for modest m.
    vectors = [
        tuple(F(v) for v in xs)
        for xs in product((-1, 0, 1), repeat=m)
    ]
    if m > 7:
        vectors = vectors[:2000] + [
            tuple(F(i - j) for j in range(m))
            for i in range(min(m, 12))
        ]

    for x in vectors:
        q1 = q_matrix(x, canonical)
        q2 = q_cfs(x)
        q3 = q_pairwise(x)
        assert q1 == q2 == q3
        assert q1 >= 0
        if q1 == 0:
            assert len(set(x)) == 1

    # A few exact permutation invariance checks.
    base = tuple(F(i - 2) for i in range(m))
    q0 = q_cfs(base)
    tested = 0
    for p in permutations(range(m)):
        permuted = tuple(base[i] for i in p)
        assert q_cfs(permuted) == q0
        tested += 1
        if tested >= 2000:
            break

    return {
        "m": m,
        "spin_dimension_n_if_even": m // 2 if m % 2 == 0 else None,
        "derived_off_diagonal_for_d_1": str(o),
        "normalization_scale": str(scale),
        "canonical_diagonal": str(canonical[0][0]),
        "canonical_off_diagonal": str(canonical[0][1]),
        "tested_vectors": len(vectors),
        "tested_permutations": tested,
    }


def verify() -> dict:
    checks = [verify_m(m) for m in range(2, 11)]

    result = {
        "status": "PASS",
        "checked_dimensions_m": [c["m"] for c in checks],
        "checks": checks,
        "conditional_theorem": (
            "Among real homogeneous quadratic forms of the spectral moduli "
            "that are invariant under all channel permutations and vanish "
            "exactly on the equal-modulus line, non-negativity fixes the form "
            "up to an overall positive scale to sum(a_i^2) - "
            "(sum(a_i)^2)/m. For m=2n this is the CFS Lagrangian."
        ),
        "not_generated": [
            "why operator-product spectral moduli are the physical variables",
            "why the leading interaction is quadratic",
            "why equal spectral moduli mean physical noninteraction/spacelike",
            "why the action is a pairwise integral over a universal measure",
            "spin dimension n",
            "the universal measure or its initial/vacuum data",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
