#!/usr/bin/env python3
"""GTRCM (REP/DER/NEG): complete-survivor-path identifiability audit.

Exact rational/symbolic audit of survivor-conditioned continuous-time
Markov generators. This program presupposes a finite state alphabet,
transition hazards and a comparison parameter; it does not generate
physical time, consciousness, or a law of nature from GTRCM ontology.

Built after the independent Svale survivor_conditioned_aliasing.py result.
"""
from __future__ import annotations

import sympy as sp


def stationary(Q: sp.Matrix) -> sp.Matrix:
    n = Q.rows
    x = sp.symbols(f"p0:{n}")
    equations = list(Q.T * sp.Matrix(x)) + [sum(x)-1]
    sol = sp.solve(equations, x, dict=True)
    assert len(sol) == 1
    p = sp.Matrix([sp.factor(sol[0][u]) for u in x])
    assert Q.T * p == sp.zeros(n, 1)
    assert all(v.is_positive for v in p)
    return p


def make_killed(Q: sp.Matrix, h: sp.Matrix, gamma: sp.Expr):
    n = Q.rows
    D = sp.diag(*h)
    K = sp.simplify(D * (Q - gamma * sp.eye(n)) * D.inv())
    death = sp.Matrix([-sum(K.row(i)) for i in range(n)])
    assert all(sp.simplify(x).is_nonnegative for x in death)
    assert K * h == -gamma * h
    assert sp.simplify(D.inv()*K*D + gamma*sp.eye(n)) == Q
    return K, death


def quasi_stationary_from_Q_h(Q: sp.Matrix, h: sp.Matrix):
    pi = stationary(Q)
    raw = sp.Matrix([pi[i] / h[i] for i in range(Q.rows)])
    return sp.simplify(raw/sum(raw))


def recover_h_from_stationary_and_survivor(Q: sp.Matrix, nu: sp.Matrix):
    pi = stationary(Q)
    h = sp.Matrix([sp.simplify(pi[i]/nu[i]) for i in range(Q.rows)])
    return sp.simplify(h/h[0])


def main():
    Q = sp.Matrix([[-1, 1], [2, -2]])
    hA = sp.Matrix([1, 1]); hB = sp.Matrix([1, sp.Rational(1,2)])
    gamma = sp.Integer(2)
    KA,dA = make_killed(Q,hA,gamma)
    KB,dB = make_killed(Q,hB,gamma)
    assert KA == sp.Matrix([[-3,1],[2,-4]])
    assert KB == sp.Matrix([[-3,2],[1,-4]])
    assert dA == sp.Matrix([2,2]) and dB == sp.Matrix([1,3])
    assert KA.charpoly().as_expr().factor() == KB.charpoly().as_expr().factor()
    assert [KA[i,i] for i in range(2)] == [KB[i,i] for i in range(2)]

    pi = stationary(Q)
    nuA = quasi_stationary_from_Q_h(Q,hA)
    nuB = quasi_stationary_from_Q_h(Q,hB)
    assert pi == sp.Matrix([sp.Rational(2,3),sp.Rational(1,3)])
    assert nuA == pi
    assert nuB == sp.Matrix([sp.Rational(1,2),sp.Rational(1,2)])
    assert recover_h_from_stationary_and_survivor(Q,nuA)==hA
    assert recover_h_from_stationary_and_survivor(Q,nuB)==hB
    assert sp.simplify(nuA.T*KA+gamma*nuA.T)==sp.zeros(1,2)
    assert sp.simplify(nuB.T*KB+gamma*nuB.T)==sp.zeros(1,2)

    T = sp.symbols('T', positive=True, real=True)
    z = sp.exp(-3*T)
    p_Q_1 = (1-z)/3
    denom = 1+p_Q_1
    # Full path likelihood ratio w.r.t. law A, conditional on alive at T.
    # It depends on the LAST internal register only, not on jump count/times.
    likelihood0 = sp.factor(1/denom)
    likelihood1 = sp.factor(2/denom)
    assert sp.simplify(likelihood0-3/(4-z)) == 0
    assert sp.simplify(likelihood1-6/(4-z)) == 0
    assert sp.simplify((1-p_Q_1)*likelihood0+p_Q_1*likelihood1-1)==0

    p_B_1=sp.factor(p_Q_1*likelihood1)
    delta=sp.factor(p_B_1-p_Q_1)
    assert sp.simplify(p_B_1-2*(1-z)/(4-z))==0
    assert sp.simplify(delta-(1-z)*(2+z)/(3*(4-z)))==0
    assert sp.limit(delta,T,sp.oo) == sp.Rational(1,6)
    assert sp.limit(p_B_1,T,sp.oo)==sp.Rational(1,2)

    # Exact nonidentifiability of all complete finite-horizon survivor paths:
    # K(gamma+c) = K(gamma) - cI, independent additional loss channel.
    c = sp.Integer(3)
    KAshift,dAshift=make_killed(Q,hA,gamma+c)
    KBshift,dBshift=make_killed(Q,hB,gamma+c)
    assert KAshift == KA-c*sp.eye(2)
    assert KBshift == KB-c*sp.eye(2)
    assert dAshift==dA+c*sp.ones(2,1)
    assert dBshift==dB+c*sp.ones(2,1)
    # K shifted has P_alive(path) -> exp(-c*T) P_alive(path), exactly;
    # normalization by S(T) cancels this factor for every full path.
    assert sp.simplify((KBshift*T).exp()-sp.exp(-c*T)*(KB*T).exp())==sp.zeros(2)
    assert sp.simplify((KAshift*T).exp()-sp.exp(-c*T)*(KA*T).exp())==sp.zeros(2)

    # Extend the gamma ambiguity to 3 registers and an active Q.
    Q3=sp.Matrix([[-3,1,2],[2,-3,1],[1,3,-4]])
    h3=sp.Matrix([1, sp.Rational(1,2), 2])
    K3,d3=make_killed(Q3,h3,sp.Integer(12))
    K3shift,d3shift=make_killed(Q3,h3,sp.Integer(17))
    assert K3shift==K3-5*sp.eye(3)
    assert d3shift==d3+5*sp.ones(3,1)
    nu3=quasi_stationary_from_Q_h(Q3,h3)
    assert recover_h_from_stationary_and_survivor(Q3,nu3)==h3
    assert sp.simplify(nu3.T*K3+12*nu3.T)==sp.zeros(1,3)

    # For any chosen equal-prior one-record binary test, best error is
    # (1-TV)/2. It stays 5/12 for A vs B as T goes large, not 1/2.
    optimal_error = sp.factor((1-delta)/2)
    assert sp.limit(optimal_error,T,sp.oo)==sp.Rational(5,12)

    print('PASS: 2x2 and 3x3 exact symbolic checks')
    print('Q:',Q.tolist(),'pi:',list(pi))
    print('KA:',KA.tolist(),'dA:',list(dA),'nuA:',list(nuA))
    print('KB:',KB.tolist(),'dB:',list(dB),'nuB:',list(nuB))
    print('complete-survivor-path LR_B/A at T: end0=',likelihood0,'end1=',likelihood1)
    print('P_B(end=1|alive T) =',p_B_1)
    print('TV for whole survivor path =',delta,' ; limit=',sp.limit(delta,T,sp.oo))
    print('optimal error one path equal priors ->',sp.limit(optimal_error,T,sp.oo))
    print('PASS: adding uniform death c=3 leaves ALL survivor-conditioned path laws identical for EACH T')
    print('PASS: Q and terminal quasi-stationary nu identify h and offdiag rates, but not gamma')


if __name__=='__main__':
    main()