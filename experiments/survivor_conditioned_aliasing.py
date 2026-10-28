#!/usr/bin/env python3
"""Exact survivor-conditioned law-aliasing counterexample.

An internal two-state register influences both local transitions and loss of
continued observer participation. No fundamental time/space is claimed:
the CTMC clock is an explicit representation (REP).

A complete cohort including terminated runs distinguishes the laws, while
the fixed initial segment of paths conditioned on continued participation to
a progressively distant recorded horizon converges to the same Doob
h-transformed generator for both laws.

Uses exact SymPy algebra, with executable assertions; no fit or randomness.
"""
from __future__ import annotations

import sympy as sp


def killed_generator(a: sp.Expr, b: sp.Expr, r: sp.Expr, gamma: sp.Expr):
    """Build physical killed law with common chosen conditioned generator.

    r = h_1 / h_0. Require d0,d1 >= 0 for physical death hazards.
    """
    q01 = a / r
    q10 = b * r
    d0 = gamma + a - a / r
    d1 = gamma + b - b * r
    assert all(sp.simplify(x).is_nonnegative for x in (q01, q10, d0, d1))
    return (
        sp.Matrix([[-q01 - d0, q01], [q10, -q10 - d1]]),
        sp.Matrix([1, r]),
        (d0, d1),
    )


def conditioned_generator(K: sp.Matrix, h: sp.Matrix, gamma: sp.Expr):
    D = sp.diag(*h)
    assert K * h == -gamma * h
    return sp.simplify(D.inv() * K * D + gamma * sp.eye(2))


def reconstruct_from_cohort(Q_star: sp.Matrix, deaths: tuple):
    """Inverse Doob theorem for finite irreducible Q* and measured death rates.

    The Perron eigenpair of M=Q*+diag(deaths) fixes the only positive
    reciprocal h (up to irrelevant normalization) and the escape exponent.
    """
    n = Q_star.rows
    assert Q_star.cols == n and len(deaths) == n
    M = Q_star + sp.diag(*deaths)
    candidates = []
    for gamma, multiplicity, basis in M.eigenvects():
        for w in basis:
            w = sp.Matrix([sp.simplify(x) for x in w])
            if all(x.is_positive is True for x in w):
                candidates.append((gamma, w))
            elif all(x.is_negative is True for x in w):
                candidates.append((gamma, -w))
    assert len(candidates) == 1, "Expected a unique positive Perron vector"
    gamma, v = candidates[0]
    h = sp.Matrix([sp.simplify(v[0] / x) for x in v])
    D_h = sp.diag(*h)
    K = sp.simplify(D_h * (Q_star - gamma * sp.eye(n)) * D_h.inv())
    assert all(sp.simplify(-sum(K.row(i)) - deaths[i]) == 0 for i in range(n))
    assert sp.simplify(D_h.inv() * K * D_h + gamma * sp.eye(n)) == Q_star
    return gamma, h, K


def main():
    a, b = sp.Integer(1), sp.Integer(2)
    Q = sp.Matrix([[-a, a], [b, -b]])
    K_A, h_A, deaths_A = killed_generator(a, b, sp.Integer(1), sp.Integer(1))
    K_B, h_B, deaths_B = killed_generator(a, b, sp.Rational(1, 2), sp.Integer(2))
    assert K_A == sp.Matrix([[-2, 1], [2, -3]])
    assert K_B == sp.Matrix([[-3, 2], [1, -4]])
    assert deaths_A == (1, 1)
    assert deaths_B == (1, 3)
    assert conditioned_generator(K_A, h_A, 1) == Q
    assert conditioned_generator(K_B, h_B, 2) == Q

    # Stronger stress test: same principal survival exponent, same COMPLETE
    # killed-generator spectrum, and same total exit hazard at each live state.
    # Observer-inclusive microscopic transitions and death channels STILL differ.
    K_A2, h_A2, deaths_A2 = killed_generator(a, b, sp.Integer(1), sp.Integer(2))
    assert K_A2 == sp.Matrix([[-3, 1], [2, -4]])
    assert deaths_A2 == (2, 2)
    assert conditioned_generator(K_A2, h_A2, 2) == Q
    assert [K_A2[i, i] for i in range(2)] == [K_B[i, i] for i in range(2)]
    assert sp.factor(K_A2.charpoly().as_expr()) == sp.factor(K_B.charpoly().as_expr())
    assert sp.factor(K_A2.charpoly().as_expr()) == (sp.Symbol("lambda") + 2) * (sp.Symbol("lambda") + 5)

    # A physically retained loss denominator restores unique identification
    # in this finite irreducible model; without it, the infinite family persists.
    for K_true, death_rates in ((K_A2, deaths_A2), (K_B, deaths_B)):
        recovered_gamma, recovered_h, recovered_K = reconstruct_from_cohort(Q, death_rates)
        assert recovered_gamma == 2 and recovered_K == K_true

    # Independent 3-register-state exact stress test (not restricted to 2x2).
    Q3 = sp.Matrix([[-3, 1, 2], [2, -3, 1], [1, 3, -4]])
    h3 = sp.Matrix([1, sp.Rational(1, 2), 2])
    D3 = sp.diag(*h3)
    K3 = D3 * (Q3 - 12 * sp.eye(3)) * D3.inv()
    deaths3 = tuple(sp.simplify(-sum(K3.row(i))) for i in range(3))
    assert deaths3 == (12, sp.Rational(55, 4), 2)
    recovered_gamma3, recovered_h3, recovered_K3 = reconstruct_from_cohort(Q3, deaths3)
    assert recovered_gamma3 == 12 and recovered_h3 == h3 and recovered_K3 == K3

    t = sp.symbols("t", real=True, nonnegative=True)
    ones = sp.ones(2, 1)
    surv_A = sp.simplify((K_A * t).exp() * ones)
    surv_A2 = sp.simplify((K_A2 * t).exp() * ones)
    surv_B = sp.simplify((K_B * t).exp() * ones)
    assert all(sp.simplify(s - sp.exp(-2*t)) == 0 for s in surv_A2)
    assert all(sp.simplify(s - sp.exp(-t)) == 0 for s in surv_A)
    expected_B = sp.Matrix([
        (4 * sp.exp(-2*t) - sp.exp(-5*t))/3,
        (2 * sp.exp(-2*t) + sp.exp(-5*t))/3,
    ])
    assert all(sp.simplify(surv_B[i] - expected_B[i]) == 0 for i in range(2))

    # Conditional finite-horizon hazards for still-live physical register.
    u_B = sp.simplify(2 * surv_B[1] / surv_B[0])
    v_B = sp.simplify(surv_B[0] / surv_B[1])
    z = sp.symbols("z", positive=True)
    u_form = 2 * (2 + z) / (4 - z)
    v_form = (4 - z) / (2 + z)
    assert sp.simplify(u_B - u_form.subs(z, sp.exp(-3*t))) == 0
    assert sp.simplify(v_B - v_form.subs(z, sp.exp(-3*t))) == 0
    assert sp.limit(u_B, t, sp.oo) == a
    assert sp.limit(v_B, t, sp.oo) == b
    assert sp.simplify(u_form - 1 - 3*z/(4-z)) == 0
    assert sp.simplify(v_form - 2 + 3*z/(2+z)) == 0

    # Infinite family: for fixed Q choose 0<r<=1 and sufficiently large gamma.
    # Here five distinct rational (r,gamma) produce the identical conditioned law.
    for r in (sp.Rational(1,4), sp.Rational(1,3),
              sp.Rational(1,2), sp.Rational(3,4), sp.Integer(1)):
        gamma = a / r
        K, h, deaths = killed_generator(a, b, r, gamma)
        assert conditioned_generator(K, h, gamma) == Q
        assert all(d >= 0 for d in deaths)

    print("PASS: distinct killed generators and death records")
    print("K_A =", K_A.tolist(), "death_A =", deaths_A)
    print("K_B =", K_B.tolist(), "death_B =", deaths_B)
    print("PASS: both asymptotically survivor-conditioned generators =", Q.tolist())
    print("STRONGER MATCH: K_A2 =", K_A2.tolist(), "deaths =", deaths_A2,
          "; K_B =", K_B.tolist(), "deaths =", deaths_B,
          "; both have full spectrum {-2,-5}, exit hazards (3,4), and conditioned Q")
    print("P_A(original auxiliary example, survive from state0 until T) = exp(-T)")
    print("P_A2(matched-spectrum example, survive from state0 until T) = exp(-2T)")
    print("P_B(survive from state0 until T) = (4 exp(-2T)-exp(-5T))/3")
    print("Finite remaining-horizon B rates: 0->1 =", u_B, "1->0 =", v_B)
    print("Absolute deviations from Q rates: 3z/(4-z), 3z/(2+z), z=exp(-3s)")
    print("PASS: exact finite-horizon convergence and 5-family parameter test")
    print("PASS: inverse-Doob reconstruction from cohort death hazards (2x2 and 3x3)")


if __name__ == "__main__":
    main()
