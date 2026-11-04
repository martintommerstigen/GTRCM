#!/usr/bin/env python3
"""Egil R24: Einstein equation as conditional thermodynamic equation of state.

Jacobson's known local-horizon construction assumes spacetime causal horizons,
Unruh temperature and entropy density eta per area. Its inferred Einstein
coupling is 2*pi/(hbar*eta), which GTRCM's P0/P1a does not fix.
No claim of deriving metric, stress tensor, thermal equilibrium or horizons.
"""
import json
import sympy as s

hbar,eta,G,kappa=s.symbols("hbar eta G kappa",positive=True)
pi=s.pi

def run():
    T=hbar*kappa/(2*pi)
    # δQ = -κ*J_T; δA = -J_R; δS=η δA
    JT, JR=s.symbols("JT JR",real=True)
    solution=s.solve(s.Eq(-kappa*JT,T*(-eta*JR)),JR)[0]
    assert s.simplify(solution-2*pi*JT/(hbar*eta))==0
    C=2*pi/(hbar*eta)
    area_eta=1/(4*hbar*G)
    assert s.simplify(C.subs(eta,area_eta)-8*pi*G)==0
    assert s.simplify(C.subs(eta,area_eta/2)-16*pi*G)==0
    # In 1+1 a symmetric tensor indistinguishable in all null
    # contractions is a multiple of the metric (a simple illustration).
    a,b,c=s.symbols("a b c")
    eqs=[s.Eq(a+2*b+c,0),s.Eq(a-2*b+c,0)]
    solutions=s.solve(eqs,(b,c),dict=True)
    assert solutions==[{b:0,c:-a}]
    return {"status":"PASS",
        "delta_horizon_area_coefficient":str(solution),
        "einstein_coupling_from_eta":str(C),
        "eta_BH":str(area_eta),
        "coupling_if_eta_BH":str(s.simplify(C.subs(eta,area_eta))),
        "coupling_if_half_entropy_density":str(s.simplify(C.subs(eta,area_eta/2))),
        "null_contraction_1_plus_1_tensor":str(solutions),
        "not_derived":"existence of local Lorentz horizons, Clausius at every horizon, Unruh relation, eta, ħ or G; geometry/thermodynamic interpretation were input"}
if __name__=="__main__":
    print(json.dumps(run(),indent=2))
