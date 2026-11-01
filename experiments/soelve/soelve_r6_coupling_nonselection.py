#!/usr/bin/env python3
"""R6: Exact countermodel to UNIQUE physical coupling from R1-R5 conditions.

Two fully reversible simultaneous complex-Lorentz response models have
the same four event families, same uniquely reconstructed common B, and
the same local phase and boost covariance, but different dimensionless
relative boost/phase response strengths, measurable per physical event.
This is a NO-GO for selecting actual constants solely by R1-R5 symmetry.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import json
from soelve_r4_metric_from_joint_events import (E,EXPECTED,mm,ms,ma,mt,sc,inv,
                           event_matrix,recover_generator,constraints,nullspace,
                           PAIR,unpack,qform_invariant)

def event(name,q):
    J=sc(event_matrix(name),F(q))
    return mm(inv(ms(E,sc(J,F(1,2)))),ma(E,sc(J,F(1,2))))
def effective_parameter(C,axis):
    if axis=="phase":
        return 2*C[1][0]/(1+C[0][0])
    if axis=="boost":
        return 2*C[2][0]/(1+C[0][0])
    raise ValueError(axis)
def fit_model(boost_q):
    selected=[("phase",F(1,2)),("boost_x",boost_q),
              ("rot_xy",F(1,2)),("rot_yz",F(1,2))]
    matrices=[event(n,q) for n,q in selected]
    generators=[recover_generator(C) for C in matrices]
    rank,forms=nullspace(constraints(generators),len(PAIR))
    assert rank==35 and len(forms)==1
    B=unpack(forms[0])
    B=sc(B,1/B[0][0])
    assert B==EXPECTED
    assert all(qform_invariant(C,B) for C in matrices)
    phase=effective_parameter(matrices[0],"phase")
    boost=effective_parameter(matrices[1],"boost")
    assert phase==F(1,2) and boost==boost_q
    # The per-event ratio is dimensionless: a common change of an abstract
    # master-unit does not alter this two-response comparison.
    return {"ratio":boost/phase,
            "boost_q":boost,"phase_q":phase,
            "boost_one_event_response":matrices[1][0][2],
            "phase_one_event_response":matrices[0][1][0],
            "inferred_metric_rank":rank,
            "same_effective_metric":True}

def run(out="r6_coupling_nonselection.json"):
    A=fit_model(F(1,3))
    B=fit_model(F(2,3))
    assert A["ratio"]==F(2,3)
    assert B["ratio"]==F(4,3)
    assert A["ratio"]!=B["ratio"]
    assert A["boost_one_event_response"]!=B["boost_one_event_response"]
    def serialize(x):
        return {k:str(v) if isinstance(v,F) else v for k,v in x.items()}
    result={"status":"REP/DER/NEG: physical coupling not selected by chosen local reversible phase+Lorentz symmetries",
        "A":serialize(A),"B":serialize(B),
        "shared":["same 8-real-dimensional local response representation",
                  "same four physically available event types",
                  "same phase/boost/spatial-rotation structure",
                  "same unique quadratic invariant up to scale",
                  "same exact local finite reversibility and covariance"],
        "discriminant":"dimensionless ratio of measured per-event boost to phase Cayley parameters, 2/3 vs 4/3",
        "unproved_physics":"What actual event repertory and physical amplitudes are generated, empirical matter/GR/Born/SM constants; assumed here are event access, 4 complex response channels, and one-event comparisons."}
    Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print("PASS: two identical-invariant and identical-contact-class models.")
    print("PASS: same uniquely reconstructed Lorentz form, independent of boost coupling.")
    print("PASS: physically distinguishable dimensionless relative response 2/3 versus 4/3.")
    print("RESULT: R1-R5 symmetries do NOT select the actual coupling ratio.")
    return result
if __name__=="__main__":run()
