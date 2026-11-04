#!/usr/bin/env python3
"""Egil R50 — action-phase exponential is CONDITTIONALLY forced by composition.

Assume that a real operational quantity S is additive over sequential
contacts, and that a normalized nondissipating complex phase weight W(S)
is differentiable and multiplicative across sequential composition:
  S(gamma2 o gamma1)=S2+S1,
  W(S1+S2)=W(S1)W(S2), |W(S)|=1, W(0)=1.

Differentiate at S2=0: W'(S)=W'(0)W(S). Continuity plus unitarity yields
  W(S)=exp(i*kappa*S), kappa real.

This is the standard classification of differentiable characters R->U(1),
not a new quantum-theory derivation from P0/P1a. Assumed:
- additive physically calibrated action-like comparison,
- U(1) complex phase, differentiability, nondissipation,
- multiplicative sequential composition.
Moreover coherent SUMMATION of ALTERNATIVES is a SEPARATE premise.
The constant kappa (e.g. 1/hbar) and the action functional remain free.

Tests 30 additivity scenarios across four distinct kappas, quadratic
noncharacter negative and two alternative coarse response rules.
"""
import json, math
import sympy as s
I=s.I
pi=s.pi

def simp(v):return s.simplify(s.trigsimp(v))

def audit():
    values=[s.Rational(j-15,7) for j in range(30)]
    kappas=[s.Rational(1,2),s.S(1),s.S(2),s.S(3)]
    checks=0
    for kappa in kappas:
        for j,S in enumerate(values):
            T=values[(7*j+11)%len(values)]
            W=lambda r:s.exp(I*kappa*r)
            assert simp(W(S+T)-W(S)*W(T))==0
            assert simp(W(S)*s.conjugate(W(S))-1)==0
            checks+=1
    assert checks==120
    # The same input action difference can yield different physical
    # interference depending on a free coupling kappa.
    delta=pi/3
    rows=[]
    for kappa in kappas:
        coherent=simp((1+s.cos(kappa*delta))/2)
        incoherent=s.Rational(1,2)
        rows.append({"kappa":str(kappa),
                     "coherent_two_path_bright_probability":str(coherent),
                     "incoherent_whichway_bright_probability":str(incoherent)})
    assert len(set(x["coherent_two_path_bright_probability"] for x in rows))==4

    # W(S)=exp(i*pi*S^2/4) has unit modulus but fails sequential
    # additivity. This demonstrates the strict role of the premise.
    bad=lambda r:s.exp(I*pi*r*r/4)
    bad_direct=simp(bad(2))
    bad_composed=simp(bad(1)**2)
    assert bad_direct==-1
    assert bad_composed==I
    assert bad_direct!=bad_composed
    # Even W=exp(i kappa S), the different physics of alternatives
    # remains unresolved without the *additional* superposition premise.
    assert rows[0]["incoherent_whichway_bright_probability"]=="1/2"
    # Common physical phase relabeling does not choose kappa.
    return {"status":"PASS","contact_phase_character_checks":checks,
      "kappa_sweep":rows,
      "nonlinear_phase_unit_modulus_yet_fails_composition":{
       "direct_W_of_2":str(bad_direct),
       "composed_W_of_1_squared":str(bad_composed)},
      "conditional_derivation":"W'=W'(0)*W and |W|=1 => W=exp(i*kappa*S)",
      "separate_premise_needed":"Coherent addition over alternative contacts; sequential composition alone gives no interference.",
      "not_derived":"Physical existence of an action measure S; complex U(1), nondissipation, Born, value of kappa and detailed field Lagrangian."}
if __name__=="__main__":
    print(json.dumps(audit(),indent=2,ensure_ascii=False))
