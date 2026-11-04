#!/usr/bin/env python3
r"""Eik R75 — reversible record formation converts ready negentropy into correlation.

Classical reversible model
--------------------------
Source S is a fair bit:
    P(S=0)=P(S=1)=1/2.

Record bit R is initially independent:
    P(R=0)=q, P(R=1)=1-q.

CNOT copy:
    S' = S,
    R' = R XOR S.

Because the map is bijective, the full joint Shannon entropy is unchanged.

Exact structural identities
---------------------------
Initial:
    H(S)=1
    H(R)=h2(q)
    I(S:R)=0
    H(S,R)=1+h2(q).

After CNOT:
- R' is exactly fair for every q, so H(R')=1;
- conditioned on S, R' is just a relabeling of R, so
      H(R'|S)=h2(q);
- therefore
      I(S:R') = H(R') - H(R'|S)
               = 1 - h2(q).

The created source-record mutual information equals the record medium's
initial binary negentropy relative to one bit:

      I_created = 1 - H(R_initial).

Global entropy is conserved. Local record entropy rises while correlation rises.

This is standard Shannon information mathematics, not a new thermodynamic law.
It is useful for GTRCM because it isolates a physical asymmetry resource for
record/provenance creation under reversible dynamics.

Status: standard information-theory DER / exact distribution DEM / GTRCM bridge.
"""

from fractions import Fraction as F
from math import log2
import json

QS=(F(1,2),F(3,5),F(3,4),F(9,10),F(1))


def cnot(s:int,r:int)->tuple[int,int]:
    return s,r^s


def initial_distribution(q:F):
    out={}
    for s in (0,1):
        out[(s,0)]=F(1,2)*q
        out[(s,1)]=F(1,2)*(1-q)
    return out


def pushforward(dist):
    out={}
    for state,p in dist.items():
        y=cnot(*state)
        out[y]=out.get(y,F(0))+p
    return out


def marginal(dist,index):
    out={0:F(0),1:F(0)}
    for state,p in dist.items():
        out[state[index]]+=p
    return out


def entropy_float(probs):
    return -sum(float(p)*log2(float(p)) for p in probs if p>0)


def joint_entropy_float(dist):
    return entropy_float(dist.values())


def mutual_information_float(dist):
    S=marginal(dist,0)
    R=marginal(dist,1)
    return (
        entropy_float(S.values())
        + entropy_float(R.values())
        - joint_entropy_float(dist)
    )


def binary_entropy(q:F):
    return entropy_float((q,1-q))


def verify():
    rows=[]

    for q in QS:
        before=initial_distribution(q)
        after=pushforward(before)

        # Exact probability conservation and bijective pushforward.
        assert sum(before.values(),F(0))==1
        assert sum(after.values(),F(0))==1

        # S remains fair; R' becomes fair exactly.
        assert marginal(after,0)=={0:F(1,2),1:F(1,2)}
        assert marginal(after,1)=={0:F(1,2),1:F(1,2)}

        Hjoint_before=joint_entropy_float(before)
        Hjoint_after=joint_entropy_float(after)
        assert abs(Hjoint_before-Hjoint_after)<1e-12

        h=binary_entropy(q)
        I_before=mutual_information_float(before)
        I_after=mutual_information_float(after)
        capacity=1-h

        assert abs(I_before)<1e-12
        assert abs(I_after-capacity)<1e-12

        H_R_before=entropy_float(marginal(before,1).values())
        H_R_after=entropy_float(marginal(after,1).values())
        assert abs(H_R_before-h)<1e-12
        assert abs(H_R_after-1)<1e-12
        assert abs((H_R_after-H_R_before)-I_after)<1e-12

        rows.append({
            "q":str(q),
            "H_record_initial_bits":round(H_R_before,12),
            "record_negentropy_capacity_bits":round(capacity,12),
            "I_source_record_before_bits":round(I_before,12),
            "I_source_record_after_bits":round(I_after,12),
            "H_record_after_bits":round(H_R_after,12),
            "H_joint_before_bits":round(Hjoint_before,12),
            "H_joint_after_bits":round(Hjoint_after,12),
        })

    # Endpoints.
    qhalf=rows[0]
    qready=rows[-1]
    assert qhalf["record_negentropy_capacity_bits"]==0.0
    assert qhalf["I_source_record_after_bits"]==0.0
    assert qready["record_negentropy_capacity_bits"]==1.0
    assert qready["I_source_record_after_bits"]==1.0

    result={
        "status":"PASS",
        "identity":"I(S:R_after) = 1 - h2(q) = 1 - H(R_before)",
        "global_joint_entropy_conserved_by_bijection":True,
        "rows":rows,
        "claim":(
            "In this reversible copy model, readable record information is "
            "created by converting pre-existing local record negentropy into "
            "source-record correlation. The full joint entropy is unchanged."
        ),
        "gtrcm_consequence":(
            "A physical medium must have available asymmetry/capacity to carry "
            "new provenance. Record creation can therefore be locally "
            "irreversible-looking while remaining globally reversible: the "
            "resource is redistributed into correlation rather than created "
            "from nothing."
        ),
        "not_claimed":[
            "Shannon entropy is fundamental thermodynamic entropy in all regimes",
            "Landauer's principle is derived here",
            "real environments are one-bit iid memories",
            "the universe's low-entropy boundary is explained",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
