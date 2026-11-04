#!/usr/bin/env python3
"""Egil R39 — rigorous one-axis empirical-identification obstruction.

A physical contact scanner that varies only theta at phi=0 obtains IDENTICAL
pure-state responses for three inequivalent full two-control dynamics:
 psi_k(theta,phi)=(cos(theta/2),exp(i*k*phi)sin(theta/2)), k=0,1,2.

All three models have identical full accessible states along phi=0, not
just identical populations. Yet if a second *physically independently
adjustable* contact direction phi becomes available, their Berry curvatures
and closed contact phases differ.

This is a standard operational-identifiability example, not new Berry
physics and not evidence that a given physical instrument realizes all
three k. Useful as a control on R33's single-parameter fringe scan, which
cannot independently identify a local 2-form without further assumptions.
"""
import sympy as s
import json

th,ph=s.symbols('theta phi',real=True)
def simp(v):return s.simplify(s.trigsimp(v))
def inner(a,b):return (a.conjugate().T*b)[0]
def qgt(psi):
    ds=[psi.diff(th),psi.diff(ph)]
    return s.Matrix([[simp(inner(u,v)-inner(u,psi)*inner(psi,v)) for v in ds] for u in ds])
def audit():
    rows=[]
    states=[]
    for k in (0,1,2):
        psi=s.Matrix([s.cos(th/2),s.exp(s.I*k*ph)*s.sin(th/2)])
        Q=qgt(psi)
        theta_alone=psi.subs(ph,0)
        assert theta_alone==s.Matrix([s.cos(th/2),s.sin(th/2)])
        g_theta=simp(s.re(Q[0,0]))
        F=simp(-2*s.im(Q[0,1]))
        assert g_theta==s.Rational(1,4)
        assert simp(F+k*s.sin(th)/2)==0
        berry_equatorial_loop=simp(-2*s.pi*k*s.sin(s.pi/4)**2)
        assert simp(berry_equatorial_loop + k*s.pi)==0
        berry_theta_pi3=simp(-2*s.pi*k*s.sin(s.pi/6)**2)
        assert simp(berry_theta_pi3+k*s.pi/2)==0
        rows.append({"k":k,"g_theta_theta":str(g_theta),
                     "Omega_theta_phi":str(F),
                     "theta_pi_over_3_phi_loop_phase":str(berry_theta_pi3),
                     "theta_only_phi_0_data":"identical for every theta"})
        states.append(psi)
    assert all(states[0].subs(ph,0)==z.subs(ph,0) for z in states)
    assert len({r["theta_pi_over_3_phi_loop_phase"] for r in rows})==3
    # For a one-variable physical control curve u -> (theta(u),phi(u)),
    # Berry 2-form pullback is identically zero: dtheta/du ∧ dphi/du du∧du.
    # This does NOT rule out measuring a Berry holonomy along a CLOSED
    # 1D loop when a coherent reference is supplied.
    return {
        "status":"PASS","three_physically_distinct_2D_comparison_laws":rows,
        "one_axis_state_tomography":"Cannot distinguish k=0,1,2 with phi=0 alone",
        "rank_obstruction":"Pullback of 2-form onto a 1-dimensional parameter scan is zero. Local two-dimensional curvature needs transverse comparison.",
        "not_claimed":"No Berry phases could ever be measured on a one-parameter closed loop; a properly closed coherent loop can show holonomy.",
        "experimental_next_control":"Actively vary at least two independent contact controls, reverse loop orientation, measure phase-sensitive closed response, and preregister competing law predictions."
    }
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
