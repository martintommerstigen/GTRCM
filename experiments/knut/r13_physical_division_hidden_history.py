#!/usr/bin/env python3
"""
Knut R13 — physical division versus mathematical hidden-state dilation.

Goal
----
Show, in the smallest exact stochastic example, why a represented intermediate
state can fail to be a physically sufficient division event even though an
analyst can always restore factorization by adding hidden history.

We use a binary source X, a visible intermediate Y, and a final response Z.

Source -> visible intermediate:
    K_XY = [[3/5, 2/5],
            [2/5, 3/5]]

Source -> final:
    K_XZ = [[9/10, 1/10],
            [1/10, 9/10]]

The two source alternatives are only weakly distinguishable from Y:
    TV(Y|X=0, Y|X=1) = 1/5.

They are much more distinguishable from Z:
    TV(Z|X=0, Z|X=1) = 4/5.

No stochastic post-processing Y -> Z can increase total-variation
distinguishability, and the unique linear candidate Q satisfying

    K_XY @ Q = K_XZ

has negative entries. Thus Y is not a sufficient Markov division.

However, if the analyst enlarges the intermediate state to M=(X,Y), then
factorization is trivial: M retains the source label X and Z is generated from
that retained label. This mathematical dilation is a valid stochastic
factorization but is a *physical* division only if the X-record is actually
preserved in some accessible physical degree of freedom.

Interpretation
--------------
- visible distinguishability revival signals failure of the Y-only Markov cut;
- it does NOT by itself prove where the missing distinction was stored;
- hidden-state dilation can always move history into a latent variable, so
  mathematical factorization is weaker than GTRCM physical division;
- a GTRCM division event must be predictively sufficient AND provenance-correct.

Status: REP / exact DER / DEM / NEG. Not quantum GEN and not a claim of
mathematical novelty.
"""

from __future__ import annotations

from fractions import Fraction
from typing import List

Matrix = List[List[Fraction]]


def matmul(a: Matrix, b: Matrix) -> Matrix:
    rows = len(a)
    inner = len(a[0])
    assert inner == len(b)
    cols = len(b[0])
    out: Matrix = [[Fraction(0) for _ in range(cols)] for _ in range(rows)]
    for i in range(rows):
        for k in range(inner):
            for j in range(cols):
                out[i][j] += a[i][k] * b[k][j]
    return out


def tv(p: List[Fraction], q: List[Fraction]) -> Fraction:
    return sum(abs(a - b) for a, b in zip(p, q)) / 2


def inverse_2x2(a: Matrix) -> Matrix:
    assert len(a) == 2 and len(a[0]) == 2
    det = a[0][0] * a[1][1] - a[0][1] * a[1][0]
    assert det != 0
    return [
        [a[1][1] / det, -a[0][1] / det],
        [-a[1][0] / det, a[0][0] / det],
    ]


def is_stochastic(a: Matrix) -> bool:
    for row in a:
        if any(x < 0 for x in row):
            return False
        if sum(row) != 1:
            return False
    return True


def main() -> None:
    K_XY: Matrix = [
        [Fraction(3, 5), Fraction(2, 5)],
        [Fraction(2, 5), Fraction(3, 5)],
    ]
    K_XZ: Matrix = [
        [Fraction(9, 10), Fraction(1, 10)],
        [Fraction(1, 10), Fraction(9, 10)],
    ]

    d_y = tv(K_XY[0], K_XY[1])
    d_z = tv(K_XZ[0], K_XZ[1])
    assert d_y == Fraction(1, 5)
    assert d_z == Fraction(4, 5)
    assert d_z > d_y

    # Unique linear candidate Q for K_XY @ Q = K_XZ.
    Q = matmul(inverse_2x2(K_XY), K_XZ)
    assert Q == [
        [Fraction(5, 2), Fraction(-3, 2)],
        [Fraction(-3, 2), Fraction(5, 2)],
    ]
    assert not is_stochastic(Q)
    assert matmul(K_XY, Q) == K_XZ

    # Hidden-history dilation M=(X,Y), state order:
    # (0,0), (0,1), (1,0), (1,1).
    K_XM: Matrix = [
        [Fraction(3, 5), Fraction(2, 5), Fraction(0), Fraction(0)],
        [Fraction(0), Fraction(0), Fraction(2, 5), Fraction(3, 5)],
    ]

    # Forget X, expose only Y.
    F_M_to_Y: Matrix = [
        [Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1)],
        [Fraction(1), Fraction(0)],
        [Fraction(0), Fraction(1)],
    ]
    assert matmul(K_XM, F_M_to_Y) == K_XY

    # Generate final Z using retained source X.
    K_MZ: Matrix = [
        [Fraction(9, 10), Fraction(1, 10)],  # X=0,Y=0
        [Fraction(9, 10), Fraction(1, 10)],  # X=0,Y=1
        [Fraction(1, 10), Fraction(9, 10)],  # X=1,Y=0
        [Fraction(1, 10), Fraction(9, 10)],  # X=1,Y=1
    ]
    assert is_stochastic(K_XM)
    assert is_stochastic(F_M_to_Y)
    assert is_stochastic(K_MZ)
    assert matmul(K_XM, K_MZ) == K_XZ

    # The hidden intermediate retains perfect source distinguishability because
    # the supports for X=0 and X=1 are disjoint.
    d_m = tv(K_XM[0], K_XM[1])
    assert d_m == 1

    print("R13 physical-division sanity check: PASS")
    print("TV at visible intermediate Y:", d_y)
    print("TV at final Z:", d_z)
    print("visible distinguishability revival factor:", d_z / d_y)
    print("unique linear Y->Z candidate Q:")
    for row in Q:
        print(" ", row)
    print("Q stochastic:", is_stochastic(Q))
    print("hidden-history M=(X,Y) factorization exact:", matmul(K_XM, K_MZ) == K_XZ)
    print("TV in hidden M:", d_m)
    print(
        "interpretation: Y is not a sufficient physical division; "
        "M restores factorization only by retaining source history"
    )


if __name__ == "__main__":
    main()
