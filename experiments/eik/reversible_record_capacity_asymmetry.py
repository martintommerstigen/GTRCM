#!/usr/bin/env python3
r"""Eik R74 — reversible record formation requires environmental asymmetry.

Classical reversible analogue of a pointer-monitoring interaction.

Source:
    S is a fair bit.

Environment/record bit before interaction:
    R=0 with probability q
    R=1 with probability 1-q.

Reversible CNOT-like interaction:
    R' = R XOR S
    S' = S.

Conditional record distributions:
    P(R'=0 | S=0)=q
    P(R'=0 | S=1)=1-q.

Their total-variation distinguishability is

    D = |2q-1|.

Therefore:
- q=1/2 (maximally unbiased/random record medium): D=0, no readable record;
- q=1 or 0 (fully asymmetric/ready medium): D=1, perfect record;
- intermediate asymmetry gives intermediate record quality.

The map is bijective for every microstate. Record formation does not require
irreversible fine dynamics, but it does require a physically asymmetric
environment preparation relative to the copied variable.

For m independent record bits with the same q, the full conditional transcript
distributions become increasingly distinguishable. We compute the exact TV
distance by binomial enumeration for rational q.

Status: elementary reversible probability DER / exact DEM / GTRCM bridge.
"""

from fractions import Fraction as F
from math import comb
import json

QS=(F(1,2),F(3,5),F(3,4),F(9,10),F(1))
MAX_M=10


def cnot(s:int,r:int)->tuple[int,int]:
    return s,r^s


def single_record_tv(q:F)->F:
    # Bernoulli(q) vs Bernoulli(1-q).
    return abs(2*q-1)


def binomial_prob(m:int,k:int,q:F)->F:
    return F(comb(m,k))*q**k*(1-q)**(m-k)


def transcript_tv(m:int,q:F)->F:
    """TV between m iid records conditioned on S=0 vs S=1.

    We aggregate by number k of zeros. Under S=0: Binomial(m,q) for zeros.
    Under S=1: Binomial(m,1-q).
    """
    total=F(0)
    for k in range(m+1):
        p0=binomial_prob(m,k,q)
        p1=binomial_prob(m,k,1-q)
        total+=abs(p0-p1)
    return total/2


def verify():
    # Microinteraction exact bijection.
    micro=[(s,r) for s in (0,1) for r in (0,1)]
    assert len({cnot(s,r) for s,r in micro})==4
    assert all(cnot(*cnot(s,r))==(s,r) for s,r in micro)

    rows=[]
    for q in QS:
        D=single_record_tv(q)
        assert F(0)<=D<=F(1)

        tvs=[]
        previous=F(0)
        for m in range(1,MAX_M+1):
            tv=transcript_tv(m,q)
            assert tv>=previous
            assert tv<=1
            previous=tv
            tvs.append(str(tv))

        rows.append({
            "ready_probability_q":str(q),
            "single_record_TV":str(D),
            "multi_record_TV_m1_to_m10":tvs,
        })

    # Key controls.
    assert single_record_tv(F(1,2))==0
    assert all(transcript_tv(m,F(1,2))==0 for m in range(1,MAX_M+1))
    assert single_record_tv(F(1))==1
    assert all(transcript_tv(m,F(1))==1 for m in range(1,MAX_M+1))

    # Intermediate records improve collectively.
    assert transcript_tv(10,F(3,5)) > transcript_tv(1,F(3,5))
    assert transcript_tv(10,F(3,4)) > transcript_tv(1,F(3,4))

    result={
        "status":"PASS",
        "micro_CNOT_bijective":True,
        "micro_CNOT_involution":True,
        "record_asymmetry_relation":"D_TV = |2q-1|",
        "q_cases":rows,
        "claim":(
            "A reversible source-record interaction creates readable provenance "
            "only when the record medium has a physical preparation asymmetry. "
            "A maximally random record bit is affected by the interaction but "
            "carries zero readable source information afterward."
        ),
        "gtrcm_consequence":(
            "Record proliferation and operational time arrows require available "
            "asymmetric record capacity, not merely interaction. A low-record/"
            "ready boundary condition is therefore a real missing ingredient in "
            "any thermodynamic-arrow derivation; reversibility alone neither "
            "creates nor forbids records."
        ),
        "not_claimed":[
            "thermodynamic entropy equals record-bit randomness",
            "real environments are iid classical bits",
            "the cosmological low-entropy boundary is derived",
            "record asymmetry selects a single quantum outcome",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
