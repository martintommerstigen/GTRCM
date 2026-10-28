#!/usr/bin/env python3
"""Exact joint law-discrimination by a finite-rate internal meter (selected q2 model).

Truls U and P have different rates with identical q2 transition support.
A physical one-shot detector event M at rate mu competes at B.
The detector may or may not physically alter competing b-hazards after firing.
With rho=1 it only registers an extra event and DOES NOT alter D probability.
Law L is unobserved true micro-mechanism U or P, with equal prepped priors.
The actual local readouts are (M,D); analyst's KL/MI uses an imagined optimal
physical decoder, not yet implemented as gates or paid for.
"""
from fractions import Fraction as F
import math,json
from pathlib import Path

def response(a,b,mu,rho):
    a,b,mu,rho=(F(str(x)) for x in (a,b,mu,rho))
    T=4*a+b+mu
    pC0=2*a/(2*a+b)
    s1=(4*a/(4*a+rho*b))*(2*a/(2*a+rho*b))
    # Physically registered M and whether eventual persistent D is reached:
    out=(4*a/T*pC0, b/T+4*a/T*(1-pC0),mu/T*s1,mu/T*(1-s1))
    assert sum(out)==1
    return out
def entropy(v):
    return -sum(x*math.log2(x) for x in v if x>0)
def info(p0,p1):
    a=[float(t) for t in p0];b=[float(t) for t in p1]
    mean=[(x+y)/2 for x,y in zip(a,b)]
    return entropy(mean)-.5*entropy(a)-.5*entropy(b)
def classifier(p0,p1):
    return F(1,2)*sum(max(x,y) for x,y in zip(p0,p1))
def marginalD(o):return o[0]+o[2],o[1]+o[3]
def marginalM(o):return o[0]+o[1],o[2]+o[3]
def main():
    entries=[]
    for mu in (F(0),F(1,10),F(1,2),F(1),F(2),F(3),F(4),F(6),F(10),F(20),F(100)):
      for rho in (F(1,2),F(1),F(2)):
        u=response(1,1,mu,rho);p=response(2,1,mu,rho)
        if rho==1:
           assert marginalD(u)[0]==F(8,15)
           assert marginalD(p)[0]==F(32,45)
        mI=info(marginalM(u),marginalM(p))
        dI=info(marginalD(u),marginalD(p))
        jointI=info(u,p)
        assert jointI>=dI-1e-12 and jointI>=mI-1e-12
        row={"mu":str(mu),"rho":str(rho),
             "I_law_outcome_bits":dI,
             "I_law_meter_bits":mI,
             "I_law_joint_bits":jointI,
             "best_one_trial_D_accuracy":float(classifier(marginalD(u),marginalD(p))),
             "best_one_trial_joint_accuracy":float(classifier(u,p)),
             "U_joint_probabilities":[str(x) for x in u],
             "P_joint_probabilities":[str(x) for x in p]}
        entries.append(row)
        if rho==1:print("PASS",row["mu"],"I(D)",round(dI,9),"I(M,D)",round(jointI,9),
                         "accuracy",round(row["best_one_trial_joint_accuracy"],8),flush=True)
    assert info(response(1,1,0,1),response(2,1,0,1))>0
    special=[r for r in entries if r["mu"]=="3" and r["rho"]=="1"][0]
    assert special["I_law_joint_bits"] > special["I_law_outcome_bits"]
    result={"model":"Truls q2 U vs P plus endogenous detector event; exact rational joint records",
      "status":["REP","DER","DEM","NEG","OPEN"],
      "priors":{"law_U":"1/2","law_P":"1/2"},
      "outcome_order":["M=0,D","M=0,F","M=1,D","M=1,F"],
      "response":"B: 4a->C, b->F, mu->M; after M b->rho*b; C: 2a->D, b->F (or rho*b)",
      "assumptions":["Selected microscopic rates and detector, equal prior law distribution, perfect reading of both physical M and terminal D.",
        "Actual decoder and detector resource cost not dynamically derived.",
        "Bayes discrimination and Shannon MI are analytical tools, not living subject comprehension.",
        "Not Born rule, no real quantum or gravity."],
      "cases":entries,
      "no_detector_bayesian_accuracy":float(classifier(marginalD(response(1,1,0,1)),marginalD(response(2,1,0,1))))}
    path=Path(__file__).with_name("truls_internal_detector_identification_results.json")
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print("PASS",len(entries),"exact conditions; SAVED",path,flush=True)
if __name__=="__main__":main()
