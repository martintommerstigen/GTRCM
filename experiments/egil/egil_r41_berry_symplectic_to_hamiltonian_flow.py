#!/usr/bin/env python3
"""Egil R41: conditional phase-space Hamiltonian law from Berry curvature.

GTRCM question: what makes phase comparison physically change, not merely
remain distinguishable? In ordinary normalized pure-state qubit quantum
mechanics the Berry curvature yields a natural symplectic form on CP^1.

For psi=(cos(theta/2),exp(i phi)sin(theta/2)),
Omega_theta_phi=-sin(theta)/2 (our R36 convention).
Choose symplectic form w=-hbar Omega and energy expectation for a
given Hamiltonian H=diag(0,E):
  w_theta_phi = hbar sin(theta)/2
  e(theta)=E sin^2(theta/2)
Hamilton's equation i_X w = de then gives dtheta/dt=0,
dphi/dt=-E/hbar, consistent with the Schrodinger equation.

This does not derive the symplectic manifold, Hamiltonian, interaction,
Born, quantum world, actual energy gap or gravitational coupling from
Martin's P0/P1a. Multiple energy functions on the SAME measured
geometry produce physically different dynamics.
"""
import json
import sympy as s

theta,phi,h,E=s.symbols("theta phi hbar E",real=True,positive=True)
def simp(x):return s.simplify(s.trigsimp(x))

def audit():
    omega=simp(h*s.sin(theta)/2)
    # Coordinates (theta,phi). 2-form matrix:
    W=s.Matrix([[0,omega],[-omega,0]])
    energy=simp(E*s.sin(theta/2)**2)
    de=s.Matrix([s.diff(energy,theta),s.diff(energy,phi)])
    # i_X w gives covector components X^i w_{ij}.
    # In matrix terms: W.T * X = dE.
    X=s.Matrix([0,-E/h])
    assert (W.T*X).applyfunc(simp)==de.applyfunc(simp)
    psi=s.Matrix([s.cos(theta/2),s.exp(s.I*phi)*s.sin(theta/2)])
    Hp=s.diag(0,E)
    dpsi_dt=s.diff(psi,phi)*X[1]
    # Equality modulo the dynamically irrelevant state-dependent global phase.
    residual=s.simplify(s.I*h*dpsi_dt-Hp*psi)
    assert residual==s.zeros(2,1)

    # The same geometric two-form remains unchanged for arbitrary E'.
    rows=[]
    for gap in (s.Rational(1,2),s.S(1),s.S(2),s.S(5)):
        velocity=s.simplify(X[1].subs({E:gap,h:1}))
        assert s.simplify((W.T*s.Matrix([0,velocity])).subs(h,1) -
                          de.subs({E:gap,h:1}))==s.zeros(2,1)
        rows.append({"gap_E_over_hbar":str(gap),
                     "phase_velocity":str(velocity),
                     "same_metric_and_symplectic_form":True})
    assert len({r["phase_velocity"] for r in rows})==4
    # At Bloch poles the parameter phi is not an observable coordinate,
    # though the formula has an apparent nonzero phase rate.
    pole=s.simplify(psi.subs(theta,0))
    assert pole==s.Matrix([1,0])
    assert psi.subs(theta,0).diff(phi)==s.zeros(2,1)
    assert simp(omega.subs(theta,0))==0
    return {
       "status":"PASS",
       "conditional_symplectic_form":"omega = hbar*sin(theta)/2 dtheta wedge dphi",
       "given_energy_function":"E sin^2(theta/2)",
       "dynamics":"dtheta/dt=0; dphi/dt=-E/hbar",
       "Hamilton_vector_equals_Schrodinger":True,
       "multiple_actual_phase_rates_compatible_with_same_geometry":rows,
       "coordinate_pole_negative":"phi is unobservable at theta=0 despite formal dphi/dt",
       "missing":"physical origin/selection of energy functional, quantum geometry, hbar, actual instrument and local clock. Geometry alone is insufficient."
    }
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
