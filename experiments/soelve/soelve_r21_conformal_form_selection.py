#!/usr/bin/env python3
"""R21: under additional physical 'no independent scale' and chosen p-form
field hypotheses, conformal invariance picks n=2p, NOT uniquely n=4.

A conventional Maxwell connection A is a one-form, and F=dA is a two-form.
Only if these are actually required does n=4 follow from the simplest
F wedge *F response being independent of conformal normalization.

This audits the logic of 2026 Bin Li / IRSP 'four-dimensional descent',
and the classical Hodge identity. It does not find the physical law GEN.
"""
import json
from pathlib import Path
import sympy as S

def pform_response(n,p,scale):
    # An exact chosen Lorentzian metric g=s^2 diag(-1,1,...).
    # F_{0,...,p-1}=1, other components 0; its contraction
    # carries p inverse metrics, its density sqrt|det(g)|=s^n.
    s=S.Rational(scale)
    g=S.diag(*([-s*s]+[s*s]*(n-1)))
    volume=S.sqrt(-g.det())
    inv=g.inv()
    F_sq=S.prod(inv[i,i] for i in range(p))
    return S.factor(volume*F_sq)

def main():
    result=[]
    for n in range(2,11):
        for p in range(1,min(n,5)+1):
            f1=pform_response(n,p,1)
            f2=pform_response(n,p,2)
            predicted=S.Integer(2)**(n-2*p)
            assert S.factor(f2/f1)==predicted
            result.append({"n":n,"form_degree_p":p,"Weyl_scale_factor":str(predicted),
                           "exactly_conformal_when_scaled":bool(f1==f2)})
    winners=[(r["n"],r["form_degree_p"]) for r in result
              if r["exactly_conformal_when_scaled"]]
    assert len(result)==39
    assert winners==[(2,1),(4,2),(6,3),(8,4),(10,5)],winners
    assert pform_response(4,2,2)==pform_response(4,2,1)
    assert pform_response(5,2,2)==2*pform_response(5,2,1)

    data={"status":"R21 DER/NEG conditional on chosen smooth Lorentz field, p-form, quadratic local action, no independent compensator",
          "identity":"sqrt(|det(Ω² g)|) |F_p|²_(Ω²g) = Ω^(n-2p) sqrt(|det g|) |F_p|²_g",
          "all_tested":len(result),
          "scale_independent_dimension_form_pairs":winners,
          "selected_Maxwell_2form_yields_n4":True,
          "same_rule_selects_n2_for_1form_and_n6_for_3form":True,
          "full_table":result,
          "warning":"Conformal invariance plus 2-form selection forces n=4 only within assumed continuum quadratic p-form field model. No necessity for 2-form, Maxwell action, U1, Born, 3+1 causal signature, gravity or actual matter laws is generated."}
    Path(__file__).with_name("r21_pform_conformal_dimension.json").write_text(
      json.dumps(data,indent=2,ensure_ascii=False)+"\n")
    print("PASS 39 exact p-form scale/metric contractions; only n=2p independent of Weyl scale.")
    print("PASS n=4 follows from p=2; n=2 and n=6 equally follow if p=1 or 3.")
    return data
if __name__=="__main__": main()
