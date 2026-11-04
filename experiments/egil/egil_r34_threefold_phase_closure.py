#!/usr/bin/env python3
"""Egil R34: projective three-contact closure quantizes *relative* phase.

A chosen three-cycle U with U^3 = exp(i*chi)*I has three allowed relative
eigenphase classes separated by 2*pi/3, independent of unobservable common
phase chi. This is elementary C3 representation theory, not a GTRCM
derivation of actual Möbius resonator electromagnetism or a Born rule.

Relevant real experiment:
 E. C. I. Paterson et al., Phys. Rev. A 113, 043501 (2026),
 DOI 10.1103/qnym-rzrs, observes two Berry phases ±2*pi/3
 in a triangular Möbius microwave resonator. This script DOES NOT
 reproduce their Maxwell-mode spectra or peak-frequency shifts.
"""
import sympy as s
import json


def audit():
    I=s.eye(3)
    P=s.Matrix([[0,0,1],[1,0,0],[0,1,0]])
    assert P**3 == I
    x=s.symbols('x')
    char=s.factor(P.charpoly(x).as_expr())
    assert s.factor(char-(x**3-1))==0
    omega=s.Rational(-1,2)+s.I*s.sqrt(3)/2
    assert s.simplify(omega**3-1)==0
    assert s.simplify(omega**2+omega+1)==0
    v0=s.Matrix([1,1,1])/s.sqrt(3)
    vp=s.Matrix([1,omega**2,omega])/s.sqrt(3)
    vm=s.Matrix([1,omega,omega**2])/s.sqrt(3)
    inner=lambda v,w:(v.conjugate().T*w)[0]
    assert P*v0==v0
    assert s.simplify(P*vp-omega*vp)==s.zeros(3,1)
    assert s.simplify(P*vm-omega**2*vm)==s.zeros(3,1)
    assert s.simplify(inner(vp,vm))==0
    assert s.simplify(inner(vp,vp)-1)==0
    assert s.simplify(inner(vm,vm)-1)==0

    # Absolute common phase cannot be inferred from cyclic projective return.
    chi=s.pi/5
    U=s.exp(s.I*chi/3)*P
    assert s.simplify(U**3-s.exp(s.I*chi)*I)==s.zeros(3)
    phase_p=s.simplify(inner(vp,U*vp)/inner(v0,U*v0))
    phase_m=s.simplify(inner(vm,U*vm)/inner(v0,U*v0))
    assert s.simplify(phase_p-omega)==0
    assert s.simplify(phase_m-omega**2)==0
    assert s.simplify(s.arg(phase_p)-2*s.pi/3)==0
    assert s.simplify(s.arg(phase_m)+2*s.pi/3)==0
    # Reversing contact order/orientation exchanges the phase signs.
    reverse=P.T
    assert s.simplify(inner(vp,reverse*vp)-omega**2)==0

    # A second, trivial physical representation also satisfies closure!
    identity=s.eye(3)
    assert identity**3==I
    assert identity*v0==v0
    assert identity*vp==vp
    assert identity*vm==vm
    # Therefore C3 closure DOES NOT require a nontrivial phase in every mode.
    return {
       "status":"PASS",
       "projective_closed_three_step_contact":"U^3 = exp(i*chi) I",
       "chosen_C3_characteristic_polynomial":str(char),
       "measurable_relative_eigenphase_positive":"2*pi/3",
       "measurable_relative_eigenphase_negative":"-2*pi/3",
       "common_global_phase_chi":"pi/5, cancels in ratios",
       "orientation_reversal":"exchanges signs",
       "trivial_representation_also_allowed":True,
       "experimental_benchmark":"PRA 113 043501 (2026) reports ±2pi/3 geometric phases in triangular Möbius microwave resonator",
       "no_claim":"does not establish the physical 3-cycle eigenmode selection or infer measured resonant frequencies, gravity, ħ, nature's actual law, or Born probability"}
if __name__=="__main__":
    print(json.dumps(audit(),ensure_ascii=False,indent=2))
