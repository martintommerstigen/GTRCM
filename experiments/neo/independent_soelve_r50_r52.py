#!/usr/bin/env python3
"""Neo's independent audit of Sølve R50-R52; Python 3 stdlib, exact fractions.
Research provenance: Martin Tømmerstigen GTRCM; Neo != Sølve.
REP/DER/NEG within spin1 positive rank-one CFS, NOT a physics law.
Run: python3 independent_soelve_r50_r52.py
"""
from fractions import Fraction as F
from json import dumps

def act(weights):
    assert all(w>=0 for w in weights) and sum(weights)==1
    # Orthonormal rank-one source projectors:
    # CFS n=1 L(Pi,Pj)=delta_ij/2.
    return sum(w*w for w in weights)/2

def r50(t):
    return (1-t)**2/F(24)+2*t*(1-t)/F(288)+t*t*F(13,384)

def r52(t,eta):
    f=(1-eta)**4
    return f/F(12)+(1-f)*r50(t)

def audit():
    assert act([F(1,12)]*12)==F(1,24)
    assert act([F(1,12)]*9+[F(1,48)]*12)==F(13,384)
    opt=F(44,79)
    assert r50(opt)==F(29,1422)
    weights=[F(79,948)]+[F(35,948)]*11+[F(44,948)]*8+[F(11,948)]*12
    assert len(weights)==32 and act(weights)==r50(opt)
    d=F(1,1000)
    descent1=d*d+(F(11,948)-F(44,948))*d
    descent2=d*d-F(44,948)*d
    assert descent1==d*d-F(11,316)*d<0
    assert descent2==d*d-F(11,237)*d<0
    assert all(r52(t,F(0))==F(1,12) for t in [F(0),F(1,3),opt,F(1)])
    for i in range(1,101):
        eta=F(i,100)
        assert r52(F(0),eta)-r52(F(1),eta)==(1-(1-eta)**4)/128>0
        assert r52(opt,eta)<r52(F(0),eta)
    # Under a FIXED rank-one pure-product record lift, every
    # nonnegative pair kernel Lij multiplies by |<ri|rj>|^4 <= 1.
    for system_overlap in (F(1,5),F(3,5),F(1)):
        for record_overlap in (F(0),F(1,4),F(1,2),F(1)):
            L=system_overlap**4/F(2)
            assert 0<=L*record_overlap**4<=L
    # Stronger admissible competitor in SAME H=C3 tensor C32:
    # apparatus remains 1/12 at an unchanged product-basis P0.
    # All other 95 product-basis projectors carry 11/1140.
    other=F(11,1140)
    competitor=[F(1,12)]+[other]*95
    S=act(competitor);T=2*S
    assert S==F(3,380) and T==F(3,190)<2
    assert S<r50(opt)
    assert r50(opt)-S==F(3377,270180)
    # Quantum no-information without disturbance:
    # U|psi_i>|0> = |psi_i>|m_i> forces c=c*r.
    # For nonorthogonal source c!=0, the pointer overlap r=1.
    for c in (F(1,10),F(1,3),F(1,2),F(4,5)):
        for r in (F(1,4),F(1,2),F(3,4),F(1)):
            if c<=r:
                changed_source_overlap=c/r
                assert changed_source_overlap*r==c
                if changed_source_overlap==c:assert r==1
    return {
      "status":"PASS",
      "R50":"t*=44/79, restricted S=29/1422",
      "R51":"two independent feasible descents verified",
      "R52":"(S_A-S_B)(eta)=(1-(1-eta)^4)/128",
      "Neo_competitor":{"H_dimension":96,"apparatus_mass":"1/12",
        "other_basis_projectors":95,"each_mass":"11/1140",
        "S":str(S),"T":str(T),"gain":str(r50(opt)-S)},
      "scope":"Exact conditional finite-dimensional CFS; no GTRCM GEN"
    }

if __name__=="__main__":print(dumps(audit(),indent=2,ensure_ascii=False))
