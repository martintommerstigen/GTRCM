#!/usr/bin/env python3
"""R31: ACTION/TRACE/VOLUME/BOUNDEDNESS do not identify an absolute CFS
time orientation in a selected 2-point measure.

More than the R30 symmetric pair: compute the ENTIRE two-support CFS
causal action for equal masses, its boundedness T, trace, and volume. All
are invariant under global conjugation, whereas the official CFS time
orientation C(x,y) is odd.

Mathematical theorem: if K is the antiunitary conjugation in an
orthonormal Hilbert basis, the spectrum of (KxK^-1)(KyK^-1) is conjugate
to the spectrum of xy. Every CFS spectral-weight action, volume, trace,
and boundedness is unchanged by simultaneously conjugating all local
correlations. But C uses i times an imaginary trace, so C -> -C.
A selector using ONLY those even invariants cannot infer the arrow sign.

This is NOT a proof that CFS is inconsistent, nor that time orientation
is an additional fundamental dynamical law. It may be a distinct
physical initial condition or merely a symmetry-equivalent redescription.
"""
import sympy as s
from pathlib import Path
import json
from soelve_r30_time_orientation import pair,orientation,spect_pair

def invariants(al,be,conjugate=False):
    x,y,px,py=pair(s.Integer(al),s.Integer(be))
    if conjugate:
        x,y,px,py=(m.conjugate() for m in (x,y,px,py))
    xy=spect_pair(x,y)
    lxy=s.sympify(xy["CFS_L"])
    lxx=s.Rational(9,2)
    lyy=s.Rational((al*al-be*be)**2,2)
    S=s.simplify((lxx+2*lxy+lyy)/4)
    wxx=s.Integer(5)
    wyy=s.Integer(al*al+be*be)
    wxy=s.sympify(xy["spectral_weight"])
    bounded=s.simplify((wxx*wxx+2*wxy*wxy+wyy*wyy)/4)
    mean_trace=s.simplify((s.trace(x)+s.trace(y))/2)
    C=orientation(x,y,px,py)
    return {"causal_action":S,"boundedness_T":bounded,
            "volume":s.Integer(1),"trace":mean_trace,
            "causal_pair_class":xy["causal_class"],"time_orientation":C}

def main():
    cases=[]
    for al,be in ((2,1),(100,1)):
        v=invariants(al,be,False)
        w=invariants(al,be,True)
        for key in ("causal_action","boundedness_T","volume",
                    "trace","causal_pair_class"):
            assert s.simplify(v[key]-w[key])==0 if key!="causal_pair_class" else v[key]==w[key]
        assert s.simplify(v["time_orientation"]+w["time_orientation"])==0
        assert v["time_orientation"]!=0
        cases.append({"alpha":al,"beta":be,
          "causal_action":str(v["causal_action"]),
          "boundedness_T":str(v["boundedness_T"]),
          "volume":str(v["volume"]),
          "trace":str(v["trace"]),
          "pair_causal_class":v["causal_pair_class"],
          "C_original":str(v["time_orientation"]),
          "C_conjugated":str(w["time_orientation"])})
    assert cases[1]["pair_causal_class"]=="timelike"
    assert cases[0]["pair_causal_class"]=="spacelike"

    data={"status":"R31 exact DER/NEG under selected two-support CFS measure; law and state not conflated",
       "physical_model":"positive universal measure rho=1/2 delta_X + 1/2 delta_Y with rank2 CFS spin1 correlations X,Y from R30",
       "global_transformation":"complex-conjugate every local operator and its support projection",
       "same_causal_action_boundedness_volume_trace_and_causal_labels":True,
       "opposite_official_CFS_time_orientation":True,
       "exact_cases":cases,
       "impossibility":"A deterministic selector only of these even CFS constraints cannot distinguish the time orientation for any conjugate pair with nonzero C; an orientation-sensitive actual relation/preparation is needed to fix its sign.",
       "crucial_limit":[
          "A complete CFS theory contains more data than these scalar constraints: full operator measure and the C(x,y) orientation functional.",
          "Opposite oriented configurations can be different initial/boundary solutions of ONE common law, not two laws.",
          "If complex conjugation is regarded as a physical equivalence, absolute sign is convention, not a novel observable.",
          "Relative orientation becomes physically meaningful only through actual coupling to participating responses; no GTRCM microevent law has been derived.",
          "No specific real physical arrow/thermodynamic irreversibility/3+1/Dirac/Einstein generated."]}
    Path(__file__).with_name("r31_full_cfs_action_orientation_no_go.json").write_text(
      json.dumps(data,indent=2,ensure_ascii=False)+"\n")
    print("PASS R31: exact two-point CFS action/constraint values preserved under conjugation.")
    print("PASS R31: time orientation flips; one case genuinely timelike.")
    print("PASS R31: even action/constraint scalars alone cannot recover the sign of C.")
    return data
if __name__=="__main__":main()
