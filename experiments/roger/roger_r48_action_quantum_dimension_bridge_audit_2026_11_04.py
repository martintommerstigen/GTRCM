#!/usr/bin/env python3
"""Roger R48: classical action cost, quantum obstruction, metric-degree ambiguity.

A proof-obligation audit for the requested COMPLETE GTRCM physics.
These are *known* mathematics in an explicitly selected representation,
cross-applied to Martin's individuation P1a, Eik R39 and Roger R47.
No claim these derive physical GR/QM or the actualized event JA.

1. Eight anonymous, reversible, local (on assumed K4) laws all create 4
   visible individuals from the same reservoir-saturated source.
2. Two of those laws have IDENTICAL aggregate 'action' (visible bit-flips)
   across all 256 states but differ under accessible k=2/k=3 preparations.
   Adding only an integrated scalar activity is not a unique law selector.
3. Local, measurement-independent, factorized hidden-variable response
   functions obey |CHSH|<=2 (all 16 deterministic assignments checked).
   Noncommuting quantum effects in a Bell state give 2 sqrt(2). Classical
   reversible relational dynamics is not automatically quantum physics.
4. A quadratic Weyl-invariant k-form term selects n=2k, NOT n=4 until k=2
   has been physically selected.
5. A chosen Gaussian-rational complex amplitude measure has I3=0 and can
   interfere at I2; complex amplitudes and grade-two positivity were input.

All computations deterministic, no randomization and no external packages.
"""
from __future__ import annotations
from fractions import Fraction
from itertools import product, combinations
from math import sqrt, comb
import json
import roger_r47_individuation_event_selection_no_go_2026_11_04 as r47


def total_visible_flips(mask:int)->int:
    return sum(sum(s[i]!=r47.law(s,mask)[i] for i in range(4)) for s in r47.STATES)


def analytic_flips(mask:int)->int:
    # For each reservoir pattern of weight k and all 2^4 visible inputs,
    # k distinct visible coordinates flip if f(k-1) is active.
    return sum(16*comb(4,k)*k*((mask>>(k-1))&1) for k in range(1,5))


def chsh_local():
    results=[]
    for a0,a1,b0,b1 in product((-1,1),repeat=4):
        s=a0*b0+a0*b1+a1*b0-a1*b1
        assert abs(s)==2
        results.append(s)
    assert len(results)==16
    return {"deterministic_local_strategies":16,
            "distinct_CHSH_values":sorted(set(results)),
            "max_absolute":max(abs(x) for x in results),
            "mixtures_also_bounded_by_2":True}


def quantum_chsh():
    # Exact symbolic identity: for |Phi+>, E(ZZ)=E(XX)=1,
    # E(ZX)=E(XZ)=0. With B0=(Z+X)/sqrt2 and
    # B1=(Z-X)/sqrt2, CHSH = 2 sqrt(2).
    # Verify the correlator using explicit real 4x4 tensor matrices on |Phi+>.
    rt=sqrt(2)
    Z=((1,0),(0,-1));X=((0,1),(1,0))
    state=(1/rt,0.0,0.0,1/rt)
    def add(a,b,s1=1,s2=1):
        return tuple(tuple(s1*a[i][j]+s2*b[i][j] for j in range(2)) for i in range(2))
    B0=add(Z,X,1/rt,1/rt)
    B1=add(Z,X,1/rt,-1/rt)
    def expectation(a,b):
        v=[]
        for i in range(2):
            for j in range(2):
                v.append(sum(a[i][k]*b[j][l]*state[2*k+l]
                             for k in range(2) for l in range(2)))
        return sum(state[i]*v[i] for i in range(4))
    correlators={
        "A0_B0":expectation(Z,B0),
        "A0_B1":expectation(Z,B1),
        "A1_B0":expectation(X,B0),
        "A1_B1":expectation(X,B1)
    }
    s=correlators["A0_B0"]+correlators["A0_B1"]+correlators["A1_B0"]-correlators["A1_B1"]
    assert abs(s-2*sqrt(2))<1e-12
    return {"state":"(|00>+|11>)/sqrt(2)",
            "chosen_measurements":"Z,X and (Z±X)/sqrt(2)",
            "quantum_CHSH":s,"expected_2sqrt2":2*sqrt(2),
            "local_classical_bound":2,
            "assumptions":"Hilbert tensor product, state, noncommuting measurements and Born expectations input"}


def quantum_measure():
    amps=((Fraction(1),Fraction(0)),(Fraction(1,2),Fraction(1,3)),
          (Fraction(-1,4),Fraction(1,5)))
    def m(indices):
        re=sum((amps[i][0] for i in indices),Fraction(0))
        im=sum((amps[i][1] for i in indices),Fraction(0))
        return re*re+im*im
    a,b,c=0,1,2
    i2_ab=m([a,b])-m([a])-m([b])
    i2_ac=m([a,c])-m([a])-m([c])
    i2_bc=m([b,c])-m([b])-m([c])
    i3=(m([a,b,c])-m([a,b])-m([a,c])-m([b,c])
        +m([a])+m([b])+m([c]))
    assert i3==0
    assert i2_ab!=0 and i2_ac!=0 and i2_bc!=0
    return {"I2_AB":str(i2_ab),"I2_AC":str(i2_ac),
            "I2_BC":str(i2_bc),"I3_ABC":str(i3),
            "physical_assumptions":"complex amplitudes, coherent combination and Born norm put in by hand"}


def audit():
    candidates=range(8,16)
    action_total={str(m):total_visible_flips(m) for m in candidates}
    for m in range(16):
        assert total_visible_flips(m)==analytic_flips(m)
    assert action_total["10"]==action_total["12"]==256
    assert r47.operational_signature(10)!=r47.operational_signature(12)
    # Both have exactly the SAME 'birth' at saturated reservoir and same
    # integrated activity; they differ on physical sources with k=2 or3.
    minimum=min(action_total.values())
    maximum=max(action_total.values())
    assert [int(k) for k,v in action_total.items() if v==minimum]==[8]
    assert [int(k) for k,v in action_total.items() if v==maximum]==[15]
    # If a minimization principle were inserted, mask8 would win;
    # if maximization were inserted, mask15 would win. Neither follows from
    # P1a or symmetry/reversibility alone.

    result={
     "status":"REP/DER/DEM/NEG: selection and continuum-physics bridge gaps, not a GEN",
     "macro_birth_compatible_physical_laws":8,
     "fully_anonymous_reversible_bijective_laws_checked":16,
     "integrated_total_visible_bit_flip_action_over_256_states":action_total,
     "identical_scalar_action_but_distinct_physical_source_responses":{
         "Eik_R39_mask10":{"action":action_total["10"],"responses":r47.operational_signature(10)},
         "alternative_mask12":{"action":action_total["12"],"responses":r47.operational_signature(12)}
     },
     "max_action_law_if_extra_maximization_postulate":15,
     "min_action_law_if_extra_minimization_postulate":8,
     "why_this_does_not_derive_LEAST_ACTION":"The action functional and optimization direction are new independent choices. Relative to fixed physical preparation the laws remain distinguishable.",
     "local_hidden_variable_CHSH_no_go":chsh_local(),
     "standard_quantum_conditional_counterregime":quantum_chsh(),
     "chosen_amplitude_quantum_measure":quantum_measure(),
     "weyl_quadratic_k_form_scale_exponent":"n - 2k",
     "weyl_invariant_dimension_given_k_form_degree":{str(k):2*k for k in range(1,6)},
     "weyl_dimension_4_not_selected_without_k_equals2":True,
     "remaining_physical_bridges":[
         "No physically generated event selector or observed probability weights",
         "No generated physical clock / Lorentz cone / metric from P0-P11",
         "No derivation of a complex strongly positive histories functional and tensor-product composition",
         "No physically independent proof of equivalence between inertial response and gravitational source",
         "No derivation of the Standard Model constants, QCD, cosmology or thermodynamic arrow",
         "A candidate is a falsifiable family, not nature's uniquely verified full theory",
     ]
    }
    print(json.dumps(result,indent=2,sort_keys=True,ensure_ascii=False))
    print("R48 ACTION / QUANTUM / DIMENSION BRIDGE AUDIT PASS")


if __name__=="__main__":
    audit()
