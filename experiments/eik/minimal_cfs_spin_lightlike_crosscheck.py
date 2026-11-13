#!/usr/bin/env python3
"""Eik R12 — cross-check of Sølve R28: minimal CFS spin dimension for a distinct lightlike class.

Priority: Sølve R28 previously established the core n=1 no-go and an n=2
construction.  This file is an independent exact cross-check for the current
Eik derivation chain; it does NOT claim priority.

Official CFS spectral classification:
- spacelike: all nontrivial eigenvalues of xy have the same absolute value;
- timelike: all are real and do not all have the same absolute value;
- lightlike: otherwise.

For spin dimension n=1, xy has at most two nontrivial eigenvalues.  Because
x,y are self-adjoint, the two eigenvalues are either both real or a complex
conjugate pair.  A conjugate pair has equal modulus.  Hence:
- real unequal moduli -> timelike;
- real equal moduli -> spacelike;
- nonreal conjugate pair -> spacelike.
No distinct lightlike class is possible.

For n=2, block-diagonal self-adjoint x,y can combine:
- one block with real unequal product spectrum {4,1};
- one block with a complex conjugate product spectrum of common modulus 2.
The full product is neither all real nor all equal-modulus -> lightlike.

Status: known DER cross-check / DEM / OPEN.
"""

from __future__ import annotations

import json
import sympy as sp


def mod2(z: sp.Expr) -> sp.Expr:
    return sp.simplify(sp.expand_complex(z * sp.conjugate(z)))


def classify(eigs: list[sp.Expr]) -> str:
    eigs = [sp.simplify(e) for e in eigs]
    all_real = all(e.is_real is True for e in eigs)
    moduli2 = [sp.simplify(mod2(e)) for e in eigs]
    same_modulus = all(sp.simplify(m - moduli2[0]) == 0 for m in moduli2[1:])

    if same_modulus:
        return "spacelike"
    if all_real:
        return "timelike"
    return "lightlike"


def verify():
    X = sp.diag(2, -1)

    # n=1 timelike example: aligned block.
    Y_time = X
    eig_time = list((X * Y_time).eigenvals().keys())
    assert sorted(eig_time, key=str) == [sp.Integer(1), sp.Integer(4)]
    assert classify(eig_time) == "timelike"

    # n=1 non-real example with rational orthogonal rotation.
    R = sp.Matrix([
        [sp.Rational(3, 5), sp.Rational(-4, 5)],
        [sp.Rational(4, 5), sp.Rational(3, 5)],
    ])
    assert sp.simplify(R.T * R - sp.eye(2)) == sp.zeros(2)

    Y_space = sp.simplify(R * X * R.T)
    eig_space = list((X * Y_space).eigenvals().keys())
    assert len(eig_space) == 2
    assert any(e.is_real is False for e in eig_space)
    assert all(sp.simplify(mod2(e) - 4) == 0 for e in eig_space)
    assert classify(eig_space) == "spacelike"

    # n=2 block sum. x,y each have exactly two positive and two negative
    # eigenvalues.  Product spectrum is the union of the two block spectra.
    x4 = sp.diag(2, -1, 2, -1)
    y4 = sp.diag(2, -1, 1, 1)  # placeholder overwritten by block matrix
    y4 = sp.diag(1, 1, 1, 1)
    y4[:2, :2] = Y_time
    y4[2:4, 2:4] = Y_space

    assert x4 == x4.T
    assert y4 == y4.T
    assert list(x4.eigenvals().values())  # nonempty

    eig4_map = (x4 * y4).eigenvals()
    eig4 = []
    for eig, mult in eig4_map.items():
        eig4.extend([sp.simplify(eig)] * mult)

    assert len(eig4) == 4
    assert sum(1 for e in eig4 if e.is_real is True) == 2
    assert sum(1 for e in eig4 if e.is_real is False) == 2
    moduli2 = sorted([sp.simplify(mod2(e)) for e in eig4], key=str)
    assert set(moduli2) == {sp.Integer(1), sp.Integer(4), sp.Integer(16)}
    assert classify(eig4) == "lightlike"

    # Signature check for x4 and y4.
    def inertia(M):
        vals = []
        for eig, mult in M.eigenvals().items():
            vals.extend([sp.N(eig)] * mult)
        return (
            sum(1 for v in vals if v > 0),
            sum(1 for v in vals if v < 0),
        )

    assert inertia(x4) == (2, 2)
    assert inertia(y4) == (2, 2)

    result = {
        "status": "PASS",
        "priority": "independent cross-check of Sølve R28; no Eik priority claim",
        "n1_timelike_product_eigenvalues": [str(e) for e in eig_time],
        "n1_complex_product_eigenvalues": [str(e) for e in eig_space],
        "n1_complex_modulus_squared": [str(mod2(e)) for e in eig_space],
        "n1_complex_classification": classify(eig_space),
        "n2_product_eigenvalues": [str(e) for e in eig4],
        "n2_product_modulus_squared": [str(mod2(e)) for e in eig4],
        "n2_classification": classify(eig4),
        "conditional_conclusion": (
            "Under the official CFS spectral classification, spin dimension "
            "n=1 has no distinct lightlike pair class, while n=2 already can. "
            "Therefore, if a nonempty distinct lightlike class is physically "
            "required and one additionally chooses the smallest sufficient "
            "balanced spin dimension, n=2 is selected."
        ),
        "not_generated": [
            "why CFS spectral causality is fundamental",
            "why a distinct lightlike class must exist",
            "why minimal sufficient spin dimension is a physical principle",
            "3+1 spacetime dimension",
            "Dirac dynamics",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
