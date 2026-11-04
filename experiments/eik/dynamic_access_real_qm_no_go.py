#!/usr/bin/env python3
r"""Eik R54 — dynamic accessibility does not select complex over real QM.

R51 showed the standard local-tomography contrast:
- two-rebit real QM has one global real-symmetric direction Y⊗Y invisible to
  every product of local real observables {I,X,Z}⊗{I,X,Z};
- complex two-qubit QM is locally tomographic.

R53 suggested a weaker GTRCM principle:
a distinction need not be locally visible NOW if an allowed reversible
internal interaction can transfer it into a local response.

This experiment tests that principle against the R51 rebit pair.

Exact algebra
-------------
Use Q(sqrt(2)) arithmetic so the real orthogonal basis change is exact.

Let
    YY = Y⊗Y  (a real symmetric 4x4 matrix)
and
    ZI = Z⊗I.

Choose the real orthogonal O whose columns are an orthonormal YY eigenbasis:
    +1: (|00>-|11>)/sqrt(2), (|01>+|10>)/sqrt(2)
    -1: (|00>+|11>)/sqrt(2), (|01>-|10>)/sqrt(2).

Then exactly
    O ZI O^T = YY.

For the two valid real density matrices
    rho± = (I ± (1/2) YY)/4,
apply the reversible real transformation
    rho -> O^T rho O
and then measure the LOCAL-real observable Z⊗I.

Its expectation is
    Tr[O^T rho± O ZI] = Tr[rho± YY] = ±1/2.

Therefore the globally hidden rebit degree can become locally measurable after
an allowed global real-orthogonal interaction.

Conclusion
----------
Dynamic local accessibility is weaker and more GTRCM-compatible than static
local tomography, but it does NOT by itself select complex quantum theory over
real quantum theory.

Status: standard real-QM linear algebra / exact algebraic DER / DEM / NEG.
"""

from __future__ import annotations
from fractions import Fraction as F
import json

# Algebraic number a + b*sqrt(2)
Q2 = tuple[F, F]
Mat = tuple[tuple[Q2, ...], ...]

ZERO: Q2 = (F(0), F(0))
ONE: Q2 = (F(1), F(0))
HALF_SQRT2: Q2 = (F(0), F(1,2))  # sqrt(2)/2 = 1/sqrt(2)


def qadd(x:Q2,y:Q2)->Q2:
    return x[0]+y[0], x[1]+y[1]


def qmul(x:Q2,y:Q2)->Q2:
    a,b=x; c,d=y
    return a*c + 2*b*d, a*d + b*c


def qscale(q:F,x:Q2)->Q2:
    return q*x[0], q*x[1]


def qneg(x:Q2)->Q2:
    return -x[0], -x[1]


def madd(A:Mat,B:Mat)->Mat:
    return tuple(tuple(qadd(A[i][j],B[i][j]) for j in range(len(A[0])))
                 for i in range(len(A)))


def mscale(q:F,A:Mat)->Mat:
    return tuple(tuple(qscale(q,A[i][j]) for j in range(len(A[0])))
                 for i in range(len(A)))


def mmul(A:Mat,B:Mat)->Mat:
    rows=[]
    for i in range(len(A)):
        row=[]
        for j in range(len(B[0])):
            z=ZERO
            for k in range(len(B)):
                z=qadd(z,qmul(A[i][k],B[k][j]))
            row.append(z)
        rows.append(tuple(row))
    return tuple(rows)


def transpose(A:Mat)->Mat:
    return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A[0])))


def trace(A:Mat)->Q2:
    z=ZERO
    for i in range(len(A)):
        z=qadd(z,A[i][i])
    return z


def eye(n:int)->Mat:
    return tuple(tuple(ONE if i==j else ZERO for j in range(n)) for i in range(n))


I4=eye(4)

# Real matrix Y⊗Y in basis |00>,|01>,|10>,|11>.
YY:Mat=(
    (ZERO,ZERO,ZERO,(F(-1),F(0))),
    (ZERO,ZERO,ONE,ZERO),
    (ZERO,ONE,ZERO,ZERO),
    ((F(-1),F(0)),ZERO,ZERO,ZERO),
)

# Local-real observable Z⊗I.
ZI:Mat=(
    (ONE,ZERO,ZERO,ZERO),
    (ZERO,ONE,ZERO,ZERO),
    (ZERO,ZERO,(F(-1),F(0)),ZERO),
    (ZERO,ZERO,ZERO,(F(-1),F(0))),
)

# Columns are normalized YY eigenvectors +,+,-,-.
r=HALF_SQRT2
nr=qneg(r)
O:Mat=(
    (r,ZERO,r,ZERO),
    (ZERO,r,ZERO,r),
    (ZERO,r,ZERO,nr),
    (nr,ZERO,r,ZERO),
)


def expectation(rho:Mat,A:Mat)->Q2:
    return trace(mmul(rho,A))


def verify():
    OT=transpose(O)

    # Exact real orthogonality.
    assert mmul(OT,O)==I4
    assert mmul(O,OT)==I4

    # Exact conjugation into the hidden global rebit direction.
    assert mmul(mmul(O,ZI),OT)==YY

    # YY^2=I.
    assert mmul(YY,YY)==I4

    alpha=F(1,2)
    rho_plus=mscale(F(1,4),madd(I4,mscale(alpha,YY)))
    rho_minus=mscale(F(1,4),madd(I4,mscale(-alpha,YY)))

    # Static local ZI expectation cannot see the sign.
    static_plus=expectation(rho_plus,ZI)
    static_minus=expectation(rho_minus,ZI)
    assert static_plus==ZERO
    assert static_minus==ZERO

    # Apply real reversible global basis change rho' = O^T rho O.
    rp=mmul(mmul(OT,rho_plus),O)
    rm=mmul(mmul(OT,rho_minus),O)

    dyn_plus=expectation(rp,ZI)
    dyn_minus=expectation(rm,ZI)
    assert dyn_plus==(F(1,2),F(0))
    assert dyn_minus==(F(-1,2),F(0))

    result={
        "status":"PASS",
        "real_orthogonal_O_exact":True,
        "conjugacy":"O (Z⊗I) O^T = Y⊗Y",
        "static_local_ZI_expectations":{
            "rho_plus":str(static_plus[0]),
            "rho_minus":str(static_minus[0]),
        },
        "after_global_real_reversible_interaction_local_ZI":{
            "rho_plus":str(dyn_plus[0]),
            "rho_minus":str(dyn_minus[0]),
        },
        "claim":(
            "The locally-tomography-hidden two-rebit Y⊗Y distinction can be "
            "converted into a local-real Z⊗I response by an exact reversible "
            "real orthogonal interaction. Dynamic local accessibility therefore "
            "does not distinguish real from complex quantum theory."
        ),
        "gtrcm_consequence":(
            "Neither static observability nor the weaker requirement that global "
            "differences can eventually become locally consequential is enough "
            "to derive complex QM. The missing quantum selector must constrain "
            "composition/transformations/probability structure more deeply."
        ),
        "not_claimed":[
            "the required global O is generated by a GTRCM-local interaction law",
            "real quantum theory is empirically correct",
            "complex QM is not locally tomographic",
            "GTRCM cannot derive complex QM by some stronger principle",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
