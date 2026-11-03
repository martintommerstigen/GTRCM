#!/usr/bin/env python3
"""Eik R9 — smooth selective indifference forces the local CFS Hessian form.

The theorem is analytic:

Let L: R^m -> R be C^2 near the line c*1, permutation invariant,
non-negative, and L(c*1)=0 along that line. Then every point c*1 is a
minimum, so grad L=0 there. Permutation invariance forces the Hessian H at
c*1 to have constant diagonal/off-diagonal entries. Because grad L(c*1)=0
for all c, differentiating along the line gives H*1=0. Hence

    H = kappa * (I - J/m),  kappa >= 0.

If the transverse Hessian is nondegenerate, kappa>0 and the leading local
response is exactly the CFS spectral variance up to scale:

    L(c*1 + delta)
      = (kappa/2) [sum delta_i^2 - (sum delta_i)^2/m]
        + o(||delta||^2).

This file uses SymPy to verify the Hessian structure on nonlinear examples
and preserves a quartic counterexample showing why the nondegenerate-Hessian
condition is necessary.

Status: DER / DEM / NEG / OPEN.  Elementary equivariant Taylor analysis.
"""

from __future__ import annotations

import json
import sympy as sp


def variance(xs):
    m = len(xs)
    return sp.expand(sum(x * x for x in xs) - sum(xs) ** 2 / sp.Integer(m))


def matrix_at_equal_line(expr, xs, c):
    h = sp.hessian(expr, xs)
    subs = {x: c for x in xs}
    return sp.simplify(h.subs(subs))


def expected_projector(m):
    return sp.eye(m) - sp.ones(m) / sp.Integer(m)


def proportionality_factor(H, P):
    # Find one non-zero P entry and infer kappa.
    m = H.rows
    for i in range(m):
        for j in range(m):
            if P[i, j] != 0:
                k = sp.simplify(H[i, j] / P[i, j])
                assert sp.simplify(H - k * P) == sp.zeros(m)
                return sp.simplify(k)
    raise AssertionError("zero projector")


def verify():
    m = 4
    xs = sp.symbols("a0:%d" % m, real=True)
    c = sp.symbols("c", real=True)
    q = variance(xs)
    P = expected_projector(m)

    # Nonlinear smooth non-negative functions of the same invariant.
    alpha = sp.Rational(7, 5)
    beta = sp.Rational(3, 2)

    examples = {
        "quadratic_Q": q,
        "Q_plus_alpha_Q2": sp.expand(q + alpha * q**2),
        "exp_Q_minus_1": sp.exp(q) - 1,
        # Counterexample: still smooth, nonnegative and zero on the line,
        # but the Hessian vanishes. Leading response is quartic.
        "quartic_Q2_counterexample": sp.expand(q**2),
    }

    data = {}
    for name, expr in examples.items():
        grad = sp.Matrix([sp.diff(expr, x) for x in xs])
        grad_eq = sp.simplify(grad.subs({x: c for x in xs}))
        assert grad_eq == sp.zeros(m, 1)

        H = matrix_at_equal_line(expr, xs, c)
        if H == sp.zeros(m):
            kappa = sp.Integer(0)
        else:
            kappa = proportionality_factor(H, P)
            assert kappa >= 0

        assert sp.simplify(H * sp.ones(m, 1)) == sp.zeros(m, 1)

        data[name] = {
            "kappa_in_H_equals_kappa_projector": str(kappa),
            "hessian": [[str(H[i, j]) for j in range(m)] for i in range(m)],
            "transverse_non_degenerate": bool(kappa != 0),
        }

    assert data["quadratic_Q"]["kappa_in_H_equals_kappa_projector"] == "2"
    assert data["Q_plus_alpha_Q2"]["kappa_in_H_equals_kappa_projector"] == "2"
    assert data["exp_Q_minus_1"]["kappa_in_H_equals_kappa_projector"] == "2"
    assert data["quartic_Q2_counterexample"]["kappa_in_H_equals_kappa_projector"] == "0"

    # Explicit second-order Taylor check for a generic transverse perturbation.
    eps = sp.symbols("eps", real=True)
    delta = sp.Matrix([1, -2, 3, -2])  # sum zero
    assert sum(delta) == 0
    subs_path = {xs[i]: c + eps * delta[i] for i in range(m)}

    series = {}
    for name, expr in examples.items():
        ser = sp.series(expr.subs(subs_path), eps, 0, 5).removeO()
        series[name] = str(sp.expand(ser))

    # Q(delta) = sum delta_i^2 = 18 for this transverse delta.
    assert sp.expand(q.subs(subs_path)) == 18 * eps**2
    assert sp.expand(examples["quartic_Q2_counterexample"].subs(subs_path)) == 324 * eps**4

    result = {
        "status": "PASS",
        "m": m,
        "examples": data,
        "transverse_path_series": series,
        "conditional_theorem": (
            "For a C^2, permutation-invariant, non-negative response with the "
            "equal-component line as a zero/minimum manifold, the Hessian on "
            "that line is kappa*(I-J/m), kappa>=0. If kappa>0, the universal "
            "leading transverse response is the CFS variance form up to scale."
        ),
        "negative_control": (
            "L=Q^2 satisfies smoothness, non-negativity, permutation symmetry "
            "and the same zero manifold but has kappa=0; its leading response "
            "is quartic. Non-degenerate second-order response is therefore an "
            "additional condition, not a logical consequence of indifference."
        ),
        "not_generated": [
            "why spectral moduli are the physical coordinates",
            "why the equal-modulus manifold is physically indifferent",
            "why the transverse Hessian is nondegenerate",
            "global exact quadratic CFS action away from the manifold",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
