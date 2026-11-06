#!/usr/bin/env python3
"""
Knut R17 — rate-scale no-go under full composition law.

Purpose
-------
Strengthen R16. It is not enough to say one-step structure leaves a parameter
free. Here the *entire continuous composition law* is held fixed.

A. Symmetric two-state continuous-time Markov semigroup:

    K_gamma(t) =
      1/2 [[1+exp(-2 gamma t), 1-exp(-2 gamma t)],
           [1-exp(-2 gamma t), 1+exp(-2 gamma t)]]

For every gamma>0:
- K_gamma(0)=I
- K_gamma(t+s)=K_gamma(t)K_gamma(s)
- stochastic, reversible, exchange-symmetric
- same stationary distribution and qualitative support for t>0
but at a fixed calibrated contact-duration tau:
    P(0->1 | tau) = (1-exp(-2 gamma tau))/2
depends on gamma.

B. Quantum one-parameter unitary group:

    U_g(t) = rotation(g t)

For every g:
- U_g(0)=I
- U_g(t+s)=U_g(t)U_g(s)
- unitarity, reversibility, same representation/composition type
but at fixed calibrated tau:
    P(1 | 0,tau)=sin^2(g tau)
depends on g.

Conclusion
----------
Even exact semigroup/group composition plus the qualitative operational
structure does not select the physical rate scale. A separate calibrated
physical relation is required.

This is elementary known mathematics; status DER/DEM/NEG, not novelty.
"""

from __future__ import annotations
import sympy as sp


def markov_kernel(gamma, t):
    e = sp.exp(-2 * gamma * t)
    return sp.Matrix([
        [(1 + e) / 2, (1 - e) / 2],
        [(1 - e) / 2, (1 + e) / 2],
    ])


def quantum_rotation(g, t):
    return sp.Matrix([
        [sp.cos(g * t), -sp.sin(g * t)],
        [sp.sin(g * t),  sp.cos(g * t)],
    ])


def main() -> None:
    g, t, s = sp.symbols("gamma t s", positive=True, real=True)

    Kt = markov_kernel(g, t)
    Ks = markov_kernel(g, s)
    Kts = markov_kernel(g, t + s)
    assert sp.simplify(Kt * Ks - Kts) == sp.zeros(2)
    assert markov_kernel(g, 0) == sp.eye(2)

    Pswap = sp.simplify(Kt[0, 1])
    assert sp.simplify(Pswap - (1 - sp.exp(-2 * g * t)) / 2) == 0

    # Exact numerical/symbolic witnesses at calibrated tau=1.
    rates = [sp.Rational(1, 4), sp.Rational(1, 2), sp.Rational(1)]
    swaps = [sp.simplify(markov_kernel(rate, 1)[0, 1]) for rate in rates]
    assert len(set(map(str, swaps))) == 3

    q, tq, sq = sp.symbols("q tq sq", real=True)
    Ut = quantum_rotation(q, tq)
    Us = quantum_rotation(q, sq)
    Uts = quantum_rotation(q, tq + sq)
    assert sp.simplify(Ut * Us - Uts) == sp.zeros(2)
    assert quantum_rotation(q, 0) == sp.eye(2)
    assert sp.simplify(Ut.T * Ut - sp.eye(2)) == sp.zeros(2)

    couplings = [sp.pi / 12, sp.pi / 6, sp.pi / 4]
    probs = [
        sp.simplify((quantum_rotation(c, 1) * sp.Matrix([1, 0]))[1] ** 2)
        for c in couplings
    ]
    assert probs == [
        1 - sp.sqrt(3) / 2,
        sp.Rational(1, 4),
        sp.Rational(1, 2),
    ]

    print("R17 rate-scale no-go: PASS")
    print("Markov semigroup law exact for arbitrary gamma")
    print("fixed tau=1 swap probabilities:", swaps)
    print("Quantum group law exact for arbitrary g")
    print("fixed tau=1 transition probabilities:", probs)
    print(
        "Conclusion: exact composition law does not select the calibrated "
        "rate/coupling scale."
    )


if __name__ == "__main__":
    main()
