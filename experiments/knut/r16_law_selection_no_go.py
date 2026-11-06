#!/usr/bin/env python3
"""
Knut R16 — qualitative-structure law-selection no-go.

Goal
----
Demonstrate, in two independent finite regimes, that fixing a broad qualitative
operational/compositional structure does not fix the quantitative law.

Regime A: symmetric two-state stochastic kernels
    K_p = [[1-p, p],
           [p, 1-p]],  0<p<1.

All K_p share:
- same support for 0<p<1,
- normalization,
- irreducibility,
- exchange symmetry 0<->1,
- stationary distribution (1/2,1/2),
- detailed balance,
- same generated one-step transition graph,
yet differ in observable transition probability p.

Regime B: one-qubit real rotations
    U(theta) = [[cos theta, -sin theta],
                [sin theta,  cos theta]]

All U(theta) share:
- unitarity/orthogonality,
- reversibility,
- determinant 1,
- composition U(a)U(b)=U(a+b),
- same Hilbert space / preparation / measurement structure,
yet give P(1|0,theta)=sin^2(theta), which differs with theta.

The theorem illustrated:
Any axiom family that is invariant under these parameter deformations cannot
uniquely determine the corresponding quantitative parameter.

This is elementary mathematics and a formalization of prior Egil R4/R26 NEG.
It is not a novel mathematical theorem.

GTRCM interpretation:
P0-P11, as currently formulated, are qualitative/structural. Unless an extra
quantitative physical bridge breaks the deformation freedom, they cannot
deductively entail a unique transition rate or interaction angle.

No CORE promotion.
"""

from __future__ import annotations

from fractions import Fraction
import sympy as sp


def check_stochastic_family() -> None:
    ps = [Fraction(1, 8), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)]
    observed = []

    for p in ps:
        K = sp.Matrix([
            [sp.Rational(1 - p), sp.Rational(p)],
            [sp.Rational(p), sp.Rational(1 - p)],
        ])

        # Normalization and strictly positive full support.
        assert all(sp.simplify(sum(K.row(i)) - 1) == 0 for i in range(2))
        assert all(K[i, j] > 0 for i in range(2) for j in range(2))

        # Exchange symmetry under permutation matrix P.
        P = sp.Matrix([[0, 1], [1, 0]])
        assert P * K * P == K

        # Uniform stationary distribution and detailed balance.
        pi = [sp.Rational(1, 2), sp.Rational(1, 2)]
        assert all(
            sp.simplify(sum(pi[i] * K[i, j] for i in range(2)) - pi[j]) == 0
            for j in range(2)
        )
        for i in range(2):
            for j in range(2):
                assert sp.simplify(pi[i] * K[i, j] - pi[j] * K[j, i]) == 0

        observed.append(K[0, 1])

    assert len(set(observed)) == len(ps)
    print("A: stochastic family PASS")
    print("   shared qualitative structure, distinct P(0->1):", observed)


def check_quantum_family() -> None:
    thetas = [sp.pi / 6, sp.pi / 4, sp.pi / 3]
    probabilities = []

    for theta in thetas:
        U = sp.Matrix([
            [sp.cos(theta), -sp.sin(theta)],
            [sp.sin(theta),  sp.cos(theta)],
        ])

        assert sp.simplify(U.T * U - sp.eye(2)) == sp.zeros(2)
        assert sp.simplify(U.det() - 1) == 0

        # Preparation |0>, measurement in computational basis.
        ket0 = sp.Matrix([1, 0])
        out = sp.simplify(U * ket0)
        p1 = sp.simplify(out[1] ** 2)
        probabilities.append(p1)

    assert probabilities == [
        sp.Rational(1, 4),
        sp.Rational(1, 2),
        sp.Rational(3, 4),
    ]

    # Exact composition law on symbolic angles.
    a, b = sp.symbols("a b", real=True)
    Ua = sp.Matrix([[sp.cos(a), -sp.sin(a)], [sp.sin(a), sp.cos(a)]])
    Ub = sp.Matrix([[sp.cos(b), -sp.sin(b)], [sp.sin(b), sp.cos(b)]])
    Uab = sp.Matrix([[sp.cos(a+b), -sp.sin(a+b)], [sp.sin(a+b), sp.cos(a+b)]])
    assert sp.simplify(Ua * Ub - Uab) == sp.zeros(2)

    print("B: quantum kinematic family PASS")
    print("   same unitary/compositional structure, distinct P(1):", probabilities)


def main() -> None:
    check_stochastic_family()
    check_quantum_family()
    print("R16 law-selection no-go control: PASS")
    print(
        "Conclusion: structural axioms invariant under a parameter deformation "
        "cannot select that parameter."
    )


if __name__ == "__main__":
    main()
