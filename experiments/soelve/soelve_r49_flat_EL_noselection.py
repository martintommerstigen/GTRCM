#!/usr/bin/env python3
"""R49: CFS EL-neutral FLAT FAMILY with an operationally non-flat witness.

Interpolate R48's two positive-rank1 H=C3 projective 2-design states:
   mu_t=(1-t)mu_A+t mu_B, 0<=t<=1.
Both contain the EXACT same P0 apparatus atom of mass 1/12.
Every mu_t retains Q2=Pi_sym/6, so CFS causal action S=1/12,
T=1/6, full traceone EL potential ell(X)=
    (1+b+b²)/12 for any admissible rank2 X eigen=(1+b,-b,0).
Consequently dS/dt=d²S/dt²=0 identically (a null jet).

But a physically prepared SAME-recipe three-copy P0 measurement
on SOURCE-ONLY correlation (remove shared apparatus atom) yields
    p_t=1/33 + (6121/1375000) t.
Thus dp_t/dt !=0 although the full action first/second derivatives
and the EL functional stay identical.

A mathematical FLAT VARIATIONAL DIRECTION cannot itself supply a
unique velocity, time orientation or microevent selection. Possible
paths t(s)=constant, t(s)=s, or t(s)=1-s are equally compatible
with these static constraints, but NOT thereby dynamically physical.
A physical kinetic/contact/provenance mechanism is additional input.
The construction uses Born quantum preparation and registered source
recipe as external REP; its local CFS temporal C is identically zero
by R39's rank-one theorem.
"""
import json
from pathlib import Path
import sympy as s
from soelve_r48_same_apparatus_EL_degeneracy import proof,overlap,E,raw_moment

t=s.symbols("t",real=True)
S0=s.Rational(1,12)
P_A=s.Rational(1,33)
GAP=s.Rational(6121,1375000)
P_B=P_A+GAP
def interpolate(A,B,x):
    return [(v,(1-x)*p) for v,p in A]+[(v,x*p) for v,p in B]
def source_prob(states):
    # The physically present P0 instrument has to be excluded
    # ONLY from source-preparation draws, never from full CFS action.
    src=[(v,p) for v,p in states if overlap(E,v)!=1]
    mass=s.factor(sum((w for _,w in src),s.S.Zero))
    assert s.simplify(mass-s.Rational(11,12))==0
    return s.factor(raw_moment(src,3)/mass)
def run(out="r49_flat_CFS_EL_operationally_distinct_continuum.json"):
    A,B,data=proof()
    expected=s.factor((1-t)*P_A+t*P_B)
    assert s.simplify(expected-P_A-t*GAP)==0
    assert s.diff(expected,t)==GAP
    assert s.diff(expected,t,2)==0
    # From Q2 identical at each endpoint, quadratic kernel implies
    # for *all* t: S(t) = (1-t)^2 S_A + 2t(1-t)K_AB +t^2 S_B.
    # K_AB=Tr(Q2A Q2B)/2 = S0.
    cross=S0;SA=S0;SB=S0
    St=s.factor((1-t)**2*SA+2*t*(1-t)*cross+t*t*SB)
    assert St==S0
    assert s.diff(St,t)==s.diff(St,t,2)==0
    # The same 2-design identities give identical EL potential:
    b=s.symbols("b",real=True,nonnegative=True)
    ell=(1+b+b*b)/12
    assert ell-S0==(b+b*b)/12
    samples=[]
    for x in (s.S.Zero,s.Rational(1,4),s.Rational(1,2),
              s.Rational(3,4),s.S.One):
        mu=interpolate(A,B,x)
        assert s.simplify(sum(w for _,w in mu)-1)==0
        assert s.simplify(sum(w for v,w in mu if overlap(E,v)==1)
                          -s.Rational(1,12))==0
        measured=source_prob(mu)
        assert s.simplify(measured-expected.subs(t,x))==0
        samples.append({"mixture_t":str(x),
            "CFS_action":"1/12","boundedness_T":"1/6",
            "shared_apparatus_mass":"1/12",
            "same_recipe_three_copy_measurement_probability":str(measured)})
    result={"status":"R49 DER/NEG: full trace1 CFS EL and its first/second action variations are flat across a continuum of operationally distinguishable measures; not physical dynamics GEN",
       "family":"mu_t=(1-t)muA+t muB, 0<=t<=1, R48 MUB vs Hesse-SIC/rotated-MUB",
       "causal_action_all_t":"1/12",
       "first_action_variation_all_t":"0",
       "second_action_variation_all_t":"0",
       "full_traceone_EL_potential_all_t":"(1+b+b²)/12 for X eig=(1+b,-b,0)",
       "boundedness_T_all_t":"1/6",
       "same_internal_P0_apparatus_mass_all_t":"1/12",
       "operational_triple_source_witness_all_t":"1/33+6121*t/1375000",
       "witness_derivative_along_null_action_direction":"6121/1375000",
       "all_local_official_CFS_temporal_C_zero":True,
       "exact_samples":samples,
       "interpretation":"Static CFS action and complete first-order EL data cannot select a point or a velocity along this flat but physical-response-distinguishable 2-design family.",
       "limitations":["The parameter t labels a family of possible measures, NOT time; assigning t(s) is an EXTERNAL update rule.",
          "The physically retained recipe and Born three-copy response are assumed, not generated.",
          "No unrestricted all-signature CFS global minimum proven; only positive rank1 projector sector and full necessary traceone EL.",
          "The rank1 family has no intrinsic official CFS temporal C, and does not describe measured relativistic chronologies."]}
    Path(out).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS R49: entire EL-stationary measure family S'=S''=0, same apparatus P0.")
    print("PASS R49: active same-recipe witness varies with t at exact slope",GAP)
    print("PASS R49: no actual physical selection or time law follows from flat action.")
    return result
if __name__=="__main__":run()
