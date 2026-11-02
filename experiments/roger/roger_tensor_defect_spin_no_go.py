#!/usr/bin/env python3
"""Roger R1: tensor-defect holonomy does not entail fermionic spin.

Finite numerical witnesses for an elementary exact algebraic counterexample.
Foundational claim checked: GTRCM old tensor appendix A, pages 107--111.
Python standard library only. This is a REP/DER/NEG, not generated physics.
"""
from math import cos, sin, pi, isclose

TOL=2e-12

def n(phi):
    return (cos(phi/2),sin(phi/2))

def q2(phi):
    x,y=n(phi)
    return ((x*x-0.5,x*y),(x*y,y*y-0.5))

def rotation(alpha):
    return ((cos(alpha),-sin(alpha)),(sin(alpha),cos(alpha)))

def mm(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2))
                       for j in range(2)) for i in range(2))

def tr(a):
    return tuple(zip(*a))

def equal(a,b,tol=TOL):
    return all(isclose(a[i][j],b[i][j],abs_tol=tol,rel_tol=0)
               for i in range(2) for j in range(2))

def check():
    # Spatial circuit around an s=1/2 disclination:
    # the representative director reverses sign, but physical Q is single-valued.
    for k in range(257):
        phi=2*pi*k/256
        x=n(phi); y=n(phi+2*pi)
        assert all(isclose(x[i],-y[i],abs_tol=TOL) for i in (0,1))
        assert equal(q2(phi),q2(phi+2*pi))

    # Global ACTIVE rotation of this rank-2 tensor is an ordinary SO(2) action.
    # Crucial: an active 2pi rotation is identity, NOT minus identity.
    for alpha in (0,pi/4,pi/2,pi,2*pi,4*pi):
        for k in range(65):
            phi=2*pi*k/64
            rot=rotation(alpha)
            assert equal(mm(mm(rot,q2(phi)),tr(rot)),q2(phi+2*alpha))
        if alpha in (2*pi,4*pi):
            assert equal(rotation(alpha),((1.,0.),(0.,1.)))
            assert equal(mm(mm(rotation(alpha),q2(.7)),tr(rotation(alpha))),q2(.7))

    # The headless director has a nontrivial spatial winding:
    # (Q_xx-Q_yy,2*Q_xy)=(cos(phi),sin(phi)).
    for k in range(257):
        phi=2*pi*k/256
        q=q2(phi)
        assert isclose(q[0][0]-q[1][1],cos(phi),abs_tol=TOL)
        assert isclose(2*q[0][1],sin(phi),abs_tol=TOL)

    # A separate SU(2) spinor representation WOULD have -I at 2pi.
    # Its introduction is an ADDITIONAL representation, not a consequence of Q.
    assert isclose(cos(pi),-1,abs_tol=TOL)
    assert isclose(cos(2*pi),1,abs_tol=TOL)
    print("PASS: n(phi+2pi)=-n(phi), but Q(phi+2pi)=Q(phi)")
    print("PASS: active SO(2) 2pi rotation leaves physical rank-2 Q unchanged")
    print("PASS: Q winding differs conceptually from an SU(2) spinor sign")
    print("THEOREM: Q transforms as R Q R^T; R(2pi)=I => Q unchanged (exact).")
    print("TOPOLOGY: pi1(RP^1)=Z, pi1(RP^(d-1))=Z2 only for d>=3.")
    print("STATUS: mathematical correction to an old GTRCM hypothesis, not new physics.")

if __name__=="__main__":
    check()
