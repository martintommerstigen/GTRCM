#!/usr/bin/env python3
r"""Eik R65 — physical individuation controls when probability additivity applies.

Framework ASSUMED
-----------------
Standard complex/real Hilbert-space amplitude geometry.

Two alternative contributions A and B reach the same later response channel but
leave physical record states |r_A>, |r_B>.

Let amplitudes be real here for exact simplicity:
    a = b = 1/2.

The combined response weight is

    mu(A union B)
      = || a r_A + b r_B ||^2
      = |a|^2 + |b|^2 + 2 a b gamma,

where
    gamma = <r_A|r_B>.

Individual weights:
    mu(A)=|a|^2=1/4
    mu(B)=|b|^2=1/4.

Therefore additive exclusive-event probability language is valid only when the
physical records are orthogonal for the relevant future response:
    gamma=0.

If gamma != 0, analyst labels A/B do not license
    mu(A union B)=mu(A)+mu(B).

Exact rational record families
------------------------------
gamma=1:
    r_A=(1,0), r_B=(1,0)
    no record individuation, full interference.

gamma=3/5:
    r_A=(1,0), r_B=(3/5,4/5)
    partial record distinction.

gamma=0:
    r_A=(1,0), r_B=(0,1)
    orthogonal record distinction, exact additivity.

Status: standard Hilbert-space DER / exact DEM / GTRCM interpretation.
"""

from fractions import Fraction as F
import json

Vec=tuple[F,F]


def inner(x:Vec,y:Vec)->F:
    return x[0]*y[0]+x[1]*y[1]


def add(x:Vec,y:Vec)->Vec:
    return x[0]+y[0],x[1]+y[1]


def scale(a:F,x:Vec)->Vec:
    return a*x[0],a*x[1]


def norm2(x:Vec)->F:
    return inner(x,x)


def verify():
    a=b=F(1,2)
    rA=(F(1),F(0))
    records={
        "indistinguishable":(F(1), (F(1),F(0))),
        "partial":(F(3,5),(F(3,5),F(4,5))),
        "orthogonal":(F(0),(F(0),F(1))),
    }

    muA=a*a
    muB=b*b
    additive=muA+muB
    assert additive==F(1,2)

    cases={}
    for name,(gamma,rB) in records.items():
        assert norm2(rA)==1
        assert norm2(rB)==1
        assert inner(rA,rB)==gamma

        combined=add(scale(a,rA),scale(b,rB))
        mu_union=norm2(combined)
        formula=muA+muB+2*a*b*gamma
        assert mu_union==formula

        interference=mu_union-additive
        distinguishability_squared=1-gamma*gamma

        cases[name]={
            "record_overlap_gamma":str(gamma),
            "mu_A":str(muA),
            "mu_B":str(muB),
            "sum_individual":str(additive),
            "mu_union":str(mu_union),
            "interference_term":str(interference),
            "record_distinguishability_squared":str(distinguishability_squared),
            "exclusive_additivity_valid":mu_union==additive,
        }

    assert cases["indistinguishable"]["mu_union"]=="1"
    assert cases["partial"]["mu_union"]=="4/5"
    assert cases["orthogonal"]["mu_union"]=="1/2"
    assert not cases["indistinguishable"]["exclusive_additivity_valid"]
    assert not cases["partial"]["exclusive_additivity_valid"]
    assert cases["orthogonal"]["exclusive_additivity_valid"]

    result={
        "status":"PASS",
        "amplitudes":{"a":str(a),"b":str(b)},
        "cases":cases,
        "claim":(
            "Probability/weight additivity across analyst-labelled alternatives "
            "is physically justified only when the relevant records make those "
            "alternatives exclusive for the future response. Nonzero record "
            "overlap retains an interference cross-term."
        ),
        "gtrcm_consequence":(
            "R58's passive refinement additivity should apply after operative "
            "individuation/decoherence of exclusive records, not before. "
            "Before that point, calling A and B two 'things' can be a human/"
            "analyst individuation unsupported by the physical response."
        ),
        "not_claimed":[
            "orthogonal records define phenomenal experience",
            "decoherence alone solves single-outcome measurement",
            "the chosen amplitudes are physically fundamental",
            "Hilbert space has been generated from P0-P11",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
