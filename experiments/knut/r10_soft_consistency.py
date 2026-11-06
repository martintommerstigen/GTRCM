#!/usr/bin/env python3
"""
Knut R10 — symbolic soft-consistency sanity check.

This is NOT a derivation of Weinberg's soft theorem.
It only checks the linear-algebra consequence used in R10:

For four generic external momenta p_i with the single linear relation
sum_i p_i = 0, the spin-2 soft consistency condition

    sum_i g_i p_i^mu = 0

has the one-dimensional solution g_1 = g_2 = g_3 = g_4.

For the analogous generic rank-2 momentum-product constraint

    sum_i g_i p_i^mu p_i^nu = 0

the chosen sample has only the trivial solution, illustrating the stronger
higher-spin obstruction in the standard soft-theorem setting.

Status: DEM of known linear algebra only. No new theorem and no claim that
the sample momenta are an on-shell physical scattering event.
"""

from __future__ import annotations

import sympy as sp


def main() -> None:
    p1 = sp.Matrix([1, 2, 3, 5])
    p2 = sp.Matrix([2, -1, 4, 1])
    p3 = sp.Matrix([-3, 1, 2, -2])
    p4 = -(p1 + p2 + p3)
    momenta = [p1, p2, p3, p4]

    assert sum(momenta, sp.zeros(4, 1)) == sp.zeros(4, 1)

    # Spin-2 soft consistency: P g = 0.
    P = sp.Matrix.hstack(*momenta)
    ns_spin2 = P.nullspace()

    assert P.rank() == 3
    assert len(ns_spin2) == 1

    v = ns_spin2[0]
    # Normalize by the first nonzero component.
    v = sp.simplify(v / v[0])
    assert v == sp.Matrix([1, 1, 1, 1])

    # Illustrative higher-spin-style constraint:
    # sum_i g_i p_i^mu p_i^nu = 0 for all symmetric (mu,nu).
    rows = []
    for mu in range(4):
        for nu in range(mu, 4):
            rows.append([p[mu] * p[nu] for p in momenta])

    M = sp.Matrix(rows)
    ns_rank2 = M.nullspace()

    assert M.rank() == 4
    assert ns_rank2 == []

    print("R10 soft-consistency sanity check: PASS")
    print("momentum matrix rank:", P.rank())
    print("spin-2 coupling nullspace basis:", list(v))
    print("rank-2 momentum-product matrix rank:", M.rank())
    print("rank-2 momentum-product nullspace: trivial")


if __name__ == "__main__":
    main()
