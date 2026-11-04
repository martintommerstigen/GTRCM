#!/usr/bin/env python3
"""Roger R53 — a 2-form and Weyl invariance still do NOT uniquely imply 4D.

Eik R81/R82 supplies a *conditional* route from local phase comparisons
to an edge connection and a loop/2-cochain curvature. Roger R52 tests
when the first loop holonomy becomes a physical candidate response.

R3/Eik bridge: if the CONTINUUM kinetic density is specifically
sqrt|g| F_{mu nu}F^{mu nu}, the Weyl factor Omega^(d-4) means d=4.

But a familiar established counterfamily of power-Maxwell/nonlinear
electrodynamics in d spacetime dimensions is

  L_d = sqrt|g| |F_{mu nu}F^{mu nu}|^(d/4)

for selected nonzero F². Under g' = Omega² g and a connection 1-form
held fixed, F'_{mu nu}=F_{mu nu}, F²->Omega^-4 F², and the
volume element ->Omega^d. Thus L_d is Weyl invariant for ANY d.
For d=4,8,12 the exponents are integer 1,2,3 so no branch ambiguity
when F² is nonzero. The d=6 case has fractional 3/2.

This is known power-Maxwell mathematics, not a new physical discovery.
It does NOT refute the explicitly QUADRATIC Eik conditional theorem.
It shows individuation-born 2-cochain + Weyl symmetry does not alone
GENERATE four spacetime dimensions; quadratic dominance, linear
weak-field regime and metric assumptions remain independent duties.

Ref: Kubiznak, Svitek, Tahamtan, Phys Rev D 110 064054 (2024).
"""
from fractions import Fraction
import json
import sympy as s

OMEGA=s.Rational(3,2)

def continuum_test(d,p):
    assert d>=3
    # Our Lorentz diagonal metric has one negative time coordinate:
    # F has ONLY spatial components F_12=+2,F_21=-2.
    g=s.diag(-1,*([1]*(d-1)))
    G=g.inv()
    F=s.zeros(d,d)
    F[1,2]=2
    F[2,1]=-2
    det=s.det(g)
    assert det==-1
    f2=sum(F[i,j]*F[k,l]*G[i,k]*G[j,l]
           for i in range(d) for j in range(d)
           for k in range(d) for l in range(d))
    assert f2==8
    g2=OMEGA**2*g
    G2=g2.inv()
    f2_new=sum(F[i,j]*F[k,l]*G2[i,k]*G2[j,l]
           for i in range(d) for j in range(d)
           for k in range(d) for l in range(d))
    assert s.simplify(f2_new/f2)==OMEGA**(-4)
    vol=s.sqrt(s.Abs(s.det(g)))
    vol_new=s.sqrt(s.Abs(s.det(g2)))
    assert s.simplify(vol_new/vol)==OMEGA**d
    base=vol*s.Abs(f2)**p
    transformed=vol_new*s.Abs(f2_new)**p
    ratio=s.simplify(transformed/base)
    expected=OMEGA**(d-4*p)
    assert s.simplify(ratio-expected)==0
    return ratio

def verify():
    cases=[]
    for d in (3,4,5,6,8,12):
        p=s.Rational(d,4)
        ratio=continuum_test(d,p)
        assert ratio==1
        quadratic_ratio=continuum_test(d,s.Integer(1))
        assert s.simplify(quadratic_ratio-OMEGA**(d-4))==0
        cases.append({
            "spacetime_dimension_assumed":d,
            "nonlinear_conformal_power_d_over_4":str(p),
            "Weyl_ratio_for_nonlinear_power":str(ratio),
            "Weyl_ratio_for_quadratic_Maxwell":str(quadratic_ratio),
            "quadratic_alone_Weyl_invariant":d==4
        })
    assert continuum_test(8,s.Integer(2))==1
    assert continuum_test(12,s.Integer(3))==1
    assert continuum_test(8,s.Integer(1))!=1

    result={
        "status":"PASS REP/DER/DEM/NEG conditional continuum Weyl test",
        "input":"n-dimensional smooth Lorentzian metric, nonzero chosen 2-form field and fixed under Weyl, metric volume element",
        "two_form_curvature_comes_from":"ASSUMED connection; discrete loop R52 alone does not generate smooth continuum F",
        "formula":"sqrt(abs(g)) * abs(F_{mu nu}F^{mu nu})^p scales by Omega^(d - 4*p)",
        "quadratic_p_equals_1_selects_dimension_4_if_action_is_fixed":True,
        "nonlinear_p_equals_d_over_4_is_conformal_in_dimensions":cases,
        "known_precedent":"power-Maxwell conformal electrodynamics, e.g. PhysRevD.110.064054 (2024)",
        "physical_missing_postulates":[
           "why a 2-form curvature is the complete leading gauge-field sector",
           "why a smooth Lorentzian metric and its volume element exist",
           "why ordinary quadratic/weak-field dynamics dominates and higher powers do not",
           "why nonlocal, higher-derivative, scalar or metric couplings are excluded",
           "why observed spacetime dimension and Einstein/Maxwell action emerge together"
        ],
        "not_claimed":[
           "a new conformal field theory discovered",
           "Eik's conditional quadratic n=4 inference is false",
           "the proposed power law is realized by nature",
           "GTRCM has generated gauge interactions or gravitational dynamics"
        ]
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R53 TWO_FORM_WITH_CONFORMAL_POWER_MAXWELL_DIMENSION_NO_GO PASS")

if __name__=="__main__":verify()
