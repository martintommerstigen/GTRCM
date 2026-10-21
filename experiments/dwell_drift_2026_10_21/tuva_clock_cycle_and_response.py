#!/usr/bin/env python3
"""Tuva Rolf / GTRCM: independent numeric checks, 2026-10-21.

Status: REP / DER / DEM / NEG; not generated physics.
Requirements: Python 3.10+, standard library only.
"""
import math


def clock_cycle_test():
    # Directed triangle 1->2, 2->3, 3->1.
    r = (math.log(2), math.log(3), math.log(0.2))
    H = sum(r)
    assert math.isclose(H, math.log(1.2), abs_tol=1e-14)
    # Equal weights: project edge ratios onto exact graph gradients.
    q = (0.0, r[0] - H/3, r[0] + r[1] - 2*H/3)
    fit = (q[1]-q[0], q[2]-q[1], q[0]-q[2])
    residual = tuple(a-b for a,b in zip(r,fit))
    assert all(math.isclose(z,H/3,abs_tol=1e-13) for z in residual)
    assert math.isclose(sum(fit),0.0,abs_tol=1e-13)
    assert math.isclose(math.sqrt(sum(z*z for z in residual)),
                        abs(H)/math.sqrt(3),abs_tol=1e-13)
    print("clock loop:", "product=", math.exp(H), "H=", H,
          "q=", q, "residual=", residual,
          "hypothetical independent-noise z=", H/(math.sqrt(3)*0.01))


def velocity(rate,u,v=1.,gradient=.2):
    return -v*v*gradient*math.expm1(-2*rate*u)/(2*rate)


def displacement(rate,u,v=1.,gradient=.2):
    return v*v*gradient/(2*rate)*(u+math.expm1(-2*rate*u)/(2*rate))


def kinetic_test():
    # Constant gradient on a sufficiently long reflecting interval, with
    # initially compact support and u before any boundary can be reached.
    v,g=1.,.2
    for r in (1.,4.):
        eps=v*g/(2*r)
        assert abs(eps)<1
        assert math.isclose(2*r*eps/v,g,abs_tol=1e-14)
        assert math.isclose(velocity(r,0),0.,abs_tol=1e-14)
        for u in (.05,.2,1.):
            h=1e-5
            numerical=(displacement(r,u+h)-displacement(r,u-h))/(2*h)
            assert math.isclose(numerical,velocity(r,u),rel_tol=1e-8,abs_tol=1e-8)
        print("kinetic:", "r=",r,"eps=",eps,"a0=",v*v*g,
              "jerk0=",-2*r*v*v*g,"mean_v_at_1=",velocity(r,1.),
              "dx_at_1=",displacement(r,1.))
    assert math.isclose(displacement(1.,1.),0.0567667641618306,abs_tol=1e-12)
    assert math.isclose(displacement(4.,1.),0.021876048321,abs_tol=1e-11)


def metric_test():
    # Compare metrics at SAME physical length ell, not same x coordinate.
    A,c,ell=.8,1.,math.pi/2
    for beta in (1.,2.):
        x=ell/beta
        q=A*math.cos(beta*x)
        alpha=math.exp(-q)
        dqdx=-A*beta*math.sin(beta*x)
        a_coord=c*c*alpha*alpha*dqdx/(beta*beta)
        a_release=c*c*dqdx/beta
        a_hold=-a_release
        assert math.isclose(a_release,-.8,abs_tol=1e-14)
        assert math.isclose(beta*a_coord/(alpha*alpha),
                            a_release,abs_tol=1e-14)
        print("metric:", "beta=",beta,"x=",x,"alpha=",alpha,
              "a_coord=",a_coord,"a_release=",a_release,
              "a_hold=",a_hold)


if __name__ == "__main__":
    clock_cycle_test()
    kinetic_test()
    metric_test()
    print("PASS: Tuva clock and response checks")
