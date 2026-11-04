#!/usr/bin/env python3
"""Eik R100 — event-first four-cycle carries the same complex difference sector.

Provenance
----------
Earlier parallel Eik work in complex_structure_from_half_exchange.py already
showed that an oriented half-exchange of pre-represented participant roles
induces J^2=-I on a swap-antisymmetric real response sector.

R99 now conditionally selects a four-cycle WITHOUT primitive global
participants:
    00 -> 10 -> 11 -> 01 -> 00
where the two relational bits encode higher-order common-locus structure and
present provenance orientation.

Question
--------
Does the event-first cycle itself contain the same quarter-turn response
geometry?

Construction
------------
Order the four relational states along the actual cycle:
    s0=00, s1=10, s2=11, s3=01.

Let U be the real permutation/Koopman representation:
    U e_j = e_(j+1 mod 4).

Decompose R^4 into:
- constant sector      c = e0+e1+e2+e3,      Uc=+c
- alternating sector   a = e0-e1+e2-e3,      Ua=-a
- difference plane
      u=e0-e2
      v=e1-e3
  with
      Uu=v
      Uv=-u
so on W=span{u,v}:
      J = U|W
      J^2 = -I.

No complex scalar was assumed to define U.

Status: standard real representation theory / exact DER / DEM.
This does not derive quantum superposition or Born probability.
"""

from fractions import Fraction as F
import json

STATE_NAMES=("00","10","11","01")

U=[
    [F(0),F(0),F(0),F(1)],
    [F(1),F(0),F(0),F(0)],
    [F(0),F(1),F(0),F(0)],
    [F(0),F(0),F(1),F(0)],
]

c=[F(1),F(1),F(1),F(1)]
a=[F(1),F(-1),F(1),F(-1)]
u=[F(1),F(0),F(-1),F(0)]
v=[F(0),F(1),F(0),F(-1)]


def mv(A,x):
    return [sum(A[i][j]*x[j] for j in range(len(x))) for i in range(len(A))]


def mm(A,B):
    return [
        [sum(A[i][k]*B[k][j] for k in range(len(B)))
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def ident(n):
    return [[F(int(i==j)) for j in range(n)] for i in range(n)]


def negate(A):
    return [[-x for x in row] for row in A]


def verify():
    I4=ident(4)
    U2=mm(U,U)
    U4=mm(U2,U2)
    assert U4==I4

    assert mv(U,c)==c
    assert mv(U,a)==[-x for x in a]
    assert mv(U,u)==v
    assert mv(U,v)==[-x for x in u]

    J=[
        [F(0),F(-1)],
        [F(1),F(0)],
    ]
    assert mm(J,J)==negate(ident(2))

    B=[c,a,u,v]
    A=[list(row) for row in zip(*B)]
    rank=0
    for col in range(4):
        pivot=next((r for r in range(rank,4) if A[r][col]!=0),None)
        if pivot is None:
            continue
        A[rank],A[pivot]=A[pivot],A[rank]
        p=A[rank][col]
        A[rank]=[x/p for x in A[rank]]
        for r in range(4):
            if r!=rank and A[r][col]!=0:
                q=A[r][col]
                A[r]=[A[r][j]-q*A[rank][j] for j in range(4)]
        rank+=1
    assert rank==4

    result={
        "status":"PASS",
        "event_first_cycle":list(STATE_NAMES),
        "full_real_response_dimension":4,
        "decomposition":{
            "constant_sector_dimension":1,
            "alternating_sector_dimension":1,
            "quarter_turn_difference_sector_dimension":2,
        },
        "difference_basis":{"u":["1","0","-1","0"],"v":["0","1","0","-1"]},
        "J_matrix":[[str(x) for x in row] for row in J],
        "J_squared":"-I",
        "claim":(
            "The conditionally selected event-first four-cycle already carries "
            "a real two-dimensional response sector on which one update is a "
            "quarter-turn J with J^2=-I. Primitive participant identity is not "
            "needed for this finite complex-structure precursor."
        ),
        "provenance_note":(
            "The complex-sector algebra is not new priority: earlier Eik work "
            "derived the analogous result from participant half-exchange. R100 "
            "shows that the bridge survives after participants are reconstructed "
            "downstream rather than stored upstream."
        ),
        "gtrcm_consequence":(
            "If the R99 event-first law and a linear response/Koopman regime are "
            "physically generated, a complex-structure precursor can be downstream "
            "of individuation dynamics rather than an ontological primitive."
        ),
        "not_claimed":[
            "R^4 response coefficients are quantum amplitudes",
            "complex scalars for the full physics are derived",
            "positive inner product is uniquely selected",
            "Born rule or interference is generated",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
