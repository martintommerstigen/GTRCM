#!/usr/bin/env python3
"""
Knut R14 — local positivity is not compositional physical admissibility.

This exact control demonstrates a standard quantum fact:

- Matrix transposition T is positive and trace-preserving on a single system:
  if rho >= 0, then rho^T >= 0 and Tr(rho^T)=Tr(rho).

- But T is not completely positive.
  Applied to one half of a Bell state, (T \otimes I)(rho_Bell) has a
  negative eigenvalue (-1/2), so the larger state is not a valid density
  operator.

GTRCM use:
A locally non-forbidden operation ("not-NEI" on isolated states) is not thereby
a physically admissible operation ("JA") when it is inserted into a larger,
actually generable context.

This is known quantum mathematics, not a new theorem and not a GTRCM
derivation of complete positivity.
"""

from __future__ import annotations

import sympy as sp


def partial_transpose_first(rho: sp.Matrix, da: int = 2, db: int = 2) -> sp.Matrix:
    out = sp.zeros(da * db, da * db)
    for a in range(da):
        for b in range(db):
            for ap in range(da):
                for bp in range(db):
                    i = a * db + b
                    j = ap * db + bp
                    it = ap * db + b
                    jt = a * db + bp
                    out[it, jt] = rho[i, j]
    return out


def main() -> None:
    # Single-system examples: transpose preserves eigenvalues/trace.
    rhos = [
        sp.Matrix([[1, 0], [0, 0]]),
        sp.Matrix([[sp.Rational(1, 2), sp.Rational(1, 3)],
                   [sp.Rational(1, 3), sp.Rational(1, 2)]]),
        sp.Matrix([[sp.Rational(3, 4), sp.I / 4],
                   [-sp.I / 4, sp.Rational(1, 4)]]),
    ]

    for rho in rhos:
        assert rho == rho.H
        assert sp.simplify(sp.trace(rho) - 1) == 0
        eigs = sorted([sp.simplify(x) for x in rho.eigenvals().keys()], key=str)
        rt = rho.T
        eigs_t = sorted([sp.simplify(x) for x in rt.eigenvals().keys()], key=str)
        assert eigs == eigs_t
        assert sp.simplify(sp.trace(rt) - 1) == 0
        assert all(x.is_nonnegative is not False for x in eigs_t)

    # Bell state |Phi+>=(|00>+|11>)/sqrt(2).
    phi = sp.Matrix([1, 0, 0, 1]) / sp.sqrt(2)
    bell = sp.simplify(phi * phi.H)
    assert sp.simplify(sp.trace(bell) - 1) == 0
    assert bell.rank() == 1

    bell_pt = partial_transpose_first(bell)
    eig_mult = bell_pt.eigenvals()
    eigenvalues = []
    for eig, mult in eig_mult.items():
        eigenvalues.extend([sp.simplify(eig)] * mult)
    eigenvalues = sorted(eigenvalues, key=lambda x: float(x))

    assert eigenvalues == [
        sp.Rational(-1, 2),
        sp.Rational(1, 2),
        sp.Rational(1, 2),
        sp.Rational(1, 2),
    ]
    assert sp.simplify(sp.trace(bell_pt) - 1) == 0

    print("R14 compositional-admissibility control: PASS")
    print("single-system transpose: positive / trace-preserving on tested states")
    print("Bell partial-transpose eigenvalues:", eigenvalues)
    print("negative eigenvalue:", eigenvalues[0])
    print("conclusion: positivity on isolated states != complete positivity")
    print("GTRCM status: known DEM; not-NEI(local) != JA(compositional)")


if __name__ == "__main__":
    main()
