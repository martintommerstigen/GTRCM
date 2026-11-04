#!/usr/bin/env python3
r"""Eik R59 — passive coarse-graining is not active unmeasurement.

Purpose
-------
Protect R58's conditional Born bridge from a GTRCM/P6 mistake.

There are two physically different operations:

A) PASSIVE RECORD COARSE-GRAINING
   A fine measurement has already produced exclusive records i.
   A later analyst/projection forgets which i within a block occurred.
   Then probabilities push forward by ordinary addition:
       P(block) = sum_{i in block} P(i).
   This is representation/coarse-labeling of the SAME physical record process.

B) ACTIVE INSTRUMENT CHANGE
   Replace the fine measurement by a different apparatus that never records the
   fine distinction.
   This can change the future physical state and therefore future statistics.

Exact qubit witness
-------------------
Assume standard qubit QM + Born rule.

Initial rho = |+x><+x|.

No Z measurement:
    later X+ probability = 1.

Perform projective Z measurement and discard/forget the Z result:
    rho -> dephase_Z(rho) = I/2
    later X+ probability = 1/2.

Thus "measure fine then forget label" is physically not equivalent to
"do not perform the fine measurement".

R58's refinement consistency is defensible only for passive quotienting of the
same already-realized exclusive record structure, or for separately justified
instrument equivalence.

Status: standard QM REP / exact DEM / NEG against overstrong refinement axiom.
"""

from fractions import Fraction as F
import json

# 2x2 real matrices are enough for this witness.
Mat = tuple[tuple[F,F],tuple[F,F]]

I:Mat=((F(1),F(0)),(F(0),F(1)))
X:Mat=((F(0),F(1)),(F(1),F(0)))
P0:Mat=((F(1),F(0)),(F(0),F(0)))
P1:Mat=((F(0),F(0)),(F(0),F(1)))
PX:Mat=((F(1,2),F(1,2)),(F(1,2),F(1,2)))
RHO_PLUS=PX


def mmul(A:Mat,B:Mat)->Mat:
    return tuple(
        tuple(sum((A[i][k]*B[k][j] for k in range(2)),F(0)) for j in range(2))
        for i in range(2)
    )  # type: ignore


def madd(A:Mat,B:Mat)->Mat:
    return tuple(
        tuple(A[i][j]+B[i][j] for j in range(2))
        for i in range(2)
    )  # type: ignore


def trace(A:Mat)->F:
    return A[0][0]+A[1][1]


def born(rho:Mat,P:Mat)->F:
    return trace(mmul(rho,P))


def sandwich(P:Mat,rho:Mat)->Mat:
    return mmul(mmul(P,rho),P)


def dephase_z(rho:Mat)->Mat:
    return madd(sandwich(P0,rho),sandwich(P1,rho))


def verify():
    # Fine Z measurement outcome probabilities.
    p0=born(RHO_PLUS,P0)
    p1=born(RHO_PLUS,P1)
    assert p0==F(1,2)
    assert p1==F(1,2)

    # Passive quotient of the already-produced record {0,1}->ANY.
    passive_union=p0+p1
    assert passive_union==1

    # If no Z measurement occurs, the future X+ outcome is certain.
    no_measurement_xplus=born(RHO_PLUS,PX)
    assert no_measurement_xplus==1

    # If Z is actually measured and the result merely forgotten, coherence is
    # physically changed.
    rho_after=dephase_z(RHO_PLUS)
    assert rho_after==((F(1,2),F(0)),(F(0),F(1,2)))
    measured_then_forgotten_xplus=born(rho_after,PX)
    assert measured_then_forgotten_xplus==F(1,2)

    assert no_measurement_xplus != measured_then_forgotten_xplus

    result={
        "status":"PASS",
        "assumed_framework":"standard qubit QM + Born rule",
        "fine_Z_probabilities":[str(p0),str(p1)],
        "passive_record_union_probability":str(passive_union),
        "future_Xplus_without_Z_measurement":str(no_measurement_xplus),
        "future_Xplus_after_Z_measurement_then_forgetting":str(
            measured_then_forgotten_xplus
        ),
        "claim":(
            "Passive coarse-graining of an already-realized record and active "
            "replacement/removal of the measurement interaction are different "
            "physical operations. The latter can change future statistics even "
            "when the fine result is later forgotten."
        ),
        "gtrcm_consequence":(
            "R58's Born/refinement argument may use representation-invariance "
            "under passive grouping of the same physical exclusive records. It "
            "must NOT assume that a coarse instrument and a fine instrument "
            "followed by erasure are physically identical. P6 forbids hiding "
            "measurement backreaction inside analyst bookkeeping."
        ),
        "not_claimed":[
            "Born is derived here",
            "all passive coarse-grainings correspond to orthogonal projectors",
            "measurement is fundamentally irreversible",
            "forgetting a record erases every physical trace",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
