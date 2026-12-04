#!/usr/bin/env python3
"""Selje: embodied-access / distributed-record synergy check, 2026-10-27.

This is elementary, classical XOR/one-time-pad algebra, NOT a new physics law.
Inspired by Martin's 'megsk' correction and Inger Lise's 10-bit physical
instrument/comparator chain. Distinguishes available interface records
from complete analyst representation. No phenomenal-consciousness claim.

X = environmental bit, R = physical but locally uncalibrated reference bit,
W = X xor R. Q = observer's comparator register initially q0.
One physical reversible gate implements Q' = Q xor W xor R = Q xor X.
All three (W,R,Q') are jointly invertible from (X,R,Q).
Unknown R or Q masks signal if the bit isn't accessible/prepared.
"""
from pathlib import Path
import math,json,itertools
def entropy(d):
    v=0.
    for p in d.values():
        if p>0: v-=p*math.log2(p)
    return v
def joint_prob(n,p_src,p_ref=.5,p_q=0.):
    # n is a tuple of variable names from X,R,W,Q,Qp.
    d={}
    for x,r,q in itertools.product((0,1), repeat=3):
        pp=(p_src if x else 1-p_src)*(p_ref if r else 1-p_ref)*(p_q if q else 1-p_q)
        if pp==0:continue
        w=x^r
        qp=q^w^r
        data=dict(X=x,R=r,W=w,Q=q,Qp=qp)
        k=tuple(data[s] for s in n)
        d[k]=d.get(k,0.)+pp
    return d
def mutual(p,x,y):
    hx=entropy(joint_prob(x,p))
    hy=entropy(joint_prob(y,p))
    hxy=entropy(joint_prob(x+y,p))
    return hx+hy-hxy
def run():
    checked=[]
    image=set()
    for x,r,q in itertools.product((0,1),repeat=3):
        w=x^r
        qp=q^w^r
        assert qp==q^x
        xrec=w^r
        qrec=qp^xrec
        assert (xrec,r,qrec)==(x,r,q)
        image.add((w,r,qp))
    assert len(image)==8
    for p in (.1,.34,.5):
        h=entropy(joint_prob(("X",),p))
        ixw=mutual(p,("X",),("W",))
        ixr=mutual(p,("X",),("R",))
        ixwr=mutual(p,("X",),("W","R"))
        ixqp=mutual(p,("X",),("Qp",))
        # With unprepared q (fair) the local terminal register alone fails.
        # Compute directly under p_q=.5.
        hx=entropy(joint_prob(("X",),p,p_q=.5))
        hqp=entropy(joint_prob(("Qp",),p,p_q=.5))
        hxqp=entropy(joint_prob(("X","Qp"),p,p_q=.5))
        ixqp_unprepared=hx+hqp-hxqp
        assert abs(ixw)<1e-11 and abs(ixr)<1e-11
        assert abs(ixwr-h)<1e-11 and abs(ixqp-h)<1e-11
        assert abs(ixqp_unprepared)<1e-11
        checked.append(dict(p_source=p,source_entropy_bits=h,
          information_X_in_unreferenced_W_bits=ixw,
          information_X_in_reference_R_alone_bits=ixr,
          information_X_in_joint_W_R_bits=ixwr,
          information_X_in_Qp_when_Q_prepared_zero_bits=ixqp,
          information_X_in_Qp_when_Q_initially_fair_bits=ixqp_unprepared))
    out={"source":"Inger Lise megsk 10-bit chain and Selje observer correction",
      "model":"classical one-time pad / reversible XOR comparator, NOT new mathematics or GTRCM GEN",
      "observable_access_groups":["W","R","W,R","Qp"],
      "theorem":"I(X;W)=I(X;R)=0; I(X;W,R)=H(X); I(X;Qp)=H(X) if Q=0 known, 0 if Q uniform unknown, for independent uniform R",
      "implementation_check":"all 8 states bijective",
      "results":checked,
      "limitations":["Physical reference and comparator access are assumed, not generated.",
       "Reversible XOR gates aren't a living organism or phenomenal experience.",
       "Current mutual information is not a complete account of historical efficacy.",
       "Joint access is an additional physically realized intervention; full array availability to experimenter is not agent access."]}
    dest=Path(__file__).resolve().parent/"accessibility_synergy_results.json"
    dest.write_text(json.dumps(out,indent=2,ensure_ascii=False))
    print("PASS 8 reversible configurations")
    for line in checked:print("SOURCE_P",line["p_source"],"H",round(line["source_entropy_bits"],9),
      "isolated",round(line["information_X_in_unreferenced_W_bits"],9),
      "joint",round(line["information_X_in_joint_W_R_bits"],9),
      "unknown_comparator",round(line["information_X_in_Qp_when_Q_initially_fair_bits"],9))
    print("SAVED",dest)
if __name__=="__main__":run()
