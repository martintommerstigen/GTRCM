#!/usr/bin/env python3
"""Eik R10 — from a history-response Hilbert space to CFS-like local operators.

Conditional finite representation bridge.

Assume a positive history/decoherence functional has already produced a
Hilbert representation H (GNS/history Hilbert).  A local physical
individuation/context x is represented only by an evaluation map

    E_x : H -> S_x

into a finite-dimensional local response space S_x with an indefinite
bilinear form J of signature (n,n).

Define the local correlation operator on H by

    F_x = - E_x^T J E_x              (real toy version).

Then:
- F_x is self-adjoint;
- rank(F_x) <= 2n;
- it has at most n positive and n negative eigenvalues;
- the local bilinear response is encoded by
      u^T F_x v = -(E_x u)^T J (E_x v);
- any local frame change G with G^T J G = J leaves F_x unchanged.

This is the finite-real analogue of the CFS local-correlation construction
x = -Psi(x)^* Psi(x).  It does NOT derive the indefinite local form J,
finite spin dimension, the evaluation maps, a universal measure, or the
causal action.

Status: REP / DER / DEM / OPEN.
"""

from __future__ import annotations

import json
import sympy as sp


J = sp.diag(1, -1)

# Three exact local evaluation maps H=R^3 -> S=R^(1,1).
EVALUATIONS = {
    "x0": sp.Matrix([
        [1, 0, 0],
        [0, 1, 0],
    ]),
    "x1": sp.Matrix([
        [1, 0, 1],
        [0, 1, 1],
    ]),
    "x2": sp.Matrix([
        [1, 1, 0],
        [0, 1, 1],
    ]),
}


def local_operator(E: sp.Matrix) -> sp.Matrix:
    return sp.simplify(-E.T * J * E)


def inertia_symmetric(M: sp.Matrix) -> tuple[int, int, int, list[str]]:
    """Exact sign count for these small symmetric examples."""
    eigs = M.eigenvals()
    pos = neg = zero = 0
    rendered = []
    for eig, mult in eigs.items():
        eig_s = sp.simplify(eig)
        rendered.extend([str(eig_s)] * mult)
        if eig_s == 0:
            zero += mult
        elif eig_s.is_positive:
            pos += mult
        elif eig_s.is_negative:
            neg += mult
        else:
            # Fallback exact numeric sign for algebraic real roots.
            val = sp.N(eig_s, 50)
            if val > 0:
                pos += mult
            elif val < 0:
                neg += mult
            else:
                raise AssertionError(f"undetermined eigenvalue sign: {eig_s}")
    return pos, neg, zero, sorted(rendered)


def matrix_strings(M: sp.Matrix) -> list[list[str]]:
    return [[str(sp.simplify(M[i, j])) for j in range(M.cols)]
            for i in range(M.rows)]


def verify():
    operators = {}
    for name, E in EVALUATIONS.items():
        F = local_operator(E)

        assert F == F.T
        assert F.rank() <= 2

        pos, neg, zero, eigs = inertia_symmetric(F)
        assert pos <= 1
        assert neg <= 1
        assert pos + neg + zero == 3

        # Check response identity on the standard basis.
        for i in range(3):
            for j in range(3):
                u = sp.eye(3)[:, i]
                v = sp.eye(3)[:, j]
                lhs = sp.simplify((u.T * F * v)[0])
                rhs = sp.simplify(-(E * u).T * J * (E * v))[0]
                assert sp.simplify(lhs - rhs) == 0

        operators[name] = {
            "evaluation": matrix_strings(E),
            "local_operator": matrix_strings(F),
            "rank": F.rank(),
            "inertia_pos_neg_zero": [pos, neg, zero],
            "eigenvalues": eigs,
            "trace": str(sp.trace(F)),
        }

    # Exact nontrivial local O(1,1) frame transformation.
    G = sp.Matrix([
        [sp.Rational(5, 3), sp.Rational(4, 3)],
        [sp.Rational(4, 3), sp.Rational(5, 3)],
    ])
    assert sp.simplify(G.T * J * G - J) == sp.zeros(2)

    gauge_checks = {}
    for name, E in EVALUATIONS.items():
        transformed = sp.simplify(G * E)
        F_before = local_operator(E)
        F_after = local_operator(transformed)
        assert sp.simplify(F_after - F_before) == sp.zeros(3)
        gauge_checks[name] = True

    # A discrete positive context measure can be pushed forward to the
    # resulting local operators.  The weights are chosen REP here.
    weights = {
        "x0": sp.Rational(1, 3),
        "x1": sp.Rational(1, 3),
        "x2": sp.Rational(1, 3),
    }
    assert sum(weights.values()) == 1

    result = {
        "status": "PASS",
        "history_hilbert_dimension": 3,
        "local_response_signature": [1, 1],
        "local_operators": operators,
        "local_frame_G": matrix_strings(G),
        "G_preserves_J": True,
        "local_operators_invariant_under_G": gauge_checks,
        "discrete_pushforward_measure_weights": {
            k: str(v) for k, v in weights.items()
        },
        "conditional_bridge": (
            "Once a Hilbert response representation H and finite indefinite "
            "local response evaluations E_x are given, the gauge-invariant "
            "local correlation operators F_x=-E_x^T J E_x automatically lie "
            "in the CFS-type finite-rank signature class. Spacetime-like "
            "operator points can therefore be representationally downstream "
            "of local response/evaluation rather than primitive objects."
        ),
        "not_generated": [
            "the positive history functional / Hilbert representation itself",
            "why local response spaces have indefinite signature (n,n)",
            "spin dimension n",
            "the physical set of local evaluation contexts",
            "the context/universal measure",
            "the causal action or its minimizer",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
