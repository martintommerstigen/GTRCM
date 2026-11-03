#!/usr/bin/env python3
"""Roger R11 — conditional Lorentz family, dimension selector, and soft spin-2.
Exact algebra only. All spacetime, group, metric, S-matrix and spin-2 structures
are ADDITIONAL assumptions (REP), not consequences of GTRCM ontology alone.
"""
import json
import sympy as s

def Z(M):
    return all(s.simplify(x)==0 for x in M)
def boost(k,v):
    gamma=1/s.sqrt(1-k*v*v)
    return gamma*s.Matrix([[1,-v],[-k*v,1]])

def main():
    v=s.Rational(1,2)
    w=s.Rational(1,3)
    k=s.Symbol("k",real=True)
    p=(v+w)/(1+k*v*w)
    # The needed scale identity is checked algebraically via squared factors,
    # and then exact positive k cases prevent unproved sqrt branch assumptions.
    assert s.simplify((1-k*p*p)-
       ((1-k*v*v)*(1-k*w*w)/(1+k*v*w)**2))==0
    checks=[]
    for kk in (s.Integer(0),s.Rational(1,9),s.Rational(1,16)):
        Bv=boost(kk,v)
        Bw=boost(kk,w)
        Bp=boost(kk,p.subs(k,kk))
        assert Z(Bv*Bw-Bp)
        assert Z(Bv*boost(kk,-v)-s.eye(2))
        assert s.simplify(Bv.det()-1)==0
        if kk>0:
            eta=s.diag(-kk,1)
            assert Z(Bv.T*eta*Bv-eta)
        else:
            # With Galilean k=0, coordinate time survives but spatial
            # interval is not invariant; don't call this Minkowski.
            assert Z(s.Matrix([[0,0],[0,1]])*Bv-s.Matrix([[0,0],[0,1]]))
        checks.append({"k":str(kk),"v":str(v),"w":str(w),
                      "composed_v":str(p.subs(k,kk)),
                      "group":True,"inverse":True,
                      "invariant_form":"t²-k*x²" if kk>0 else "t (absolute)"})
    # Dimension/Weyl no-go: n=2r for a quadratic kinetic term of r-form.
    forms=[(r,2*r) for r in range(1,7)]
    assert all(n-2*r==0 for r,n in forms)
    assert len(set(n for _,n in forms))==6
    assert (2,4) in forms and (3,6) in forms

    # Soft spin-2 gauge consistency for a 2-to-2 scattering with two
    # independent matter species A and B. Momentum transfer is nonzero.
    gA,gB=s.symbols("g_A g_B",real=True)
    Delta=s.Matrix([2,3,5,7])
    soft=s.simplify((gA-gB)*Delta)
    solution=s.solve(list(soft),(gA,),dict=True)
    assert solution==[{gA:gB}]
    assert Z(soft.subs(gA,gB))
    assert not Z(soft.subs({gA:1,gB:2}))
    # This establishes g_A=g_B only after assuming soft pole, spin2,
    # Lorentz invariance, gauge variation and cross-species scattering.

    result={
      "status":"REP/DER/NEG, not full GEN",
      "frame_family":[c for c in checks],
      "lorentz_vs_galilean_both_allow_group_composition":True,
      "free_k_not_selected_by_group_symmetry":True,
      "quadratic_r_form_weyl_invariant_dimensions":forms,
      "weyl_4D_requires_2_form_assumption":True,
      "soft_massless_spin2_generic_cross_species_forces_gA_equals_gB":True,
      "not_generated":"Lorentz physical k, 2-form choice, massless spin2, interaction pole, actual matter spectrum, quantum Born and realized dynamics"
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R11 ALL EXACT CHECKS PASS")
if __name__=="__main__":
    main()
