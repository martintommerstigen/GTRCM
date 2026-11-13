#!/usr/bin/env python3
"""Eik R102 — transition incidence supplies a canonical positive norm on the J-sector.

Upstream
--------
R99 conditionally selects the event-first four-cycle
    s0 -> s1 -> s2 -> s3 -> s0.
R100 shows its real permutation/Koopman representation has a 2D difference
sector W=span{u,v} on which J^2=-I.

Question
--------
Can the same transition structure supply a natural positive quadratic form,
rather than introducing an arbitrary Euclidean norm by hand?

Construction
------------
Let B be the unsigned incidence matrix between:
- rows: the four relational states s0..s3;
- columns: the four actual transition-events t_j=(s_j,s_(j+1)).

Define the state Gram/Laplacian-like positive matrix
    H = B B^T.

Then for every real response vector x:
    x^T H x = ||B^T x||^2 >= 0.

For C4:
    H = 2I + A(C4).

Decomposition under cycle update:
- constant sector c: eigenvalue 4
- alternating sector a: eigenvalue 0
- J-sector W=span{u,v}: eigenvalue 2 on BOTH directions.

Therefore
    H|_W = 2 I
and the transition-incidence geometry gives a positive J-invariant norm on the
phase/difference sector automatically up to the overall incidence convention.

This is still NOT a quantum inner product or probability rule.

Status: exact finite linear algebra DER / DEM / conditional bridge.
"""

from fractions import Fraction as F
from itertools import product
import json

N=4

# Transition t_j joins state j to state j+1 mod4.
B=[
    [F(int(i==j or i==(j+1)%N)) for j in range(N)]
    for i in range(N)
]

c=[F(1),F(1),F(1),F(1)]
a=[F(1),F(-1),F(1),F(-1)]
u=[F(1),F(0),F(-1),F(0)]
v=[F(0),F(1),F(0),F(-1)]


def transpose(A):
    return [list(row) for row in zip(*A)]


def mm(A,B):
    return [
        [sum(A[i][k]*B[k][j] for k in range(len(B)))
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def mv(A,x):
    return [sum(A[i][j]*x[j] for j in range(len(x))) for i in range(len(A))]


def dot(x,y):
    return sum(a*b for a,b in zip(x,y))


def quad(A,x):
    return dot(x,mv(A,x))


def verify():
    H=mm(B,transpose(B))

    expected=[
        [F(2),F(1),F(0),F(1)],
        [F(1),F(2),F(1),F(0)],
        [F(0),F(1),F(2),F(1)],
        [F(1),F(0),F(1),F(2)],
    ]
    assert H==expected

    assert mv(H,c)==[F(4)*x for x in c]
    assert mv(H,a)==[F(0)]*4
    assert mv(H,u)==[F(2)*x for x in u]
    assert mv(H,v)==[F(2)*x for x in v]

    # Exhaust small integer response vectors: positivity identity.
    checked=0
    zero_nonzero=[]
    for x in product((-2,-1,0,1,2),repeat=4):
        if x==(0,0,0,0):
            continue
        xx=[F(z) for z in x]
        q=quad(H,xx)
        Bt_x=mv(transpose(B),xx)
        rhs=dot(Bt_x,Bt_x)
        assert q==rhs
        assert q>=0
        if q==0:
            zero_nonzero.append(x)
        checked+=1

    # Nullspace on this integer grid is exactly alternating multiples.
    assert zero_nonzero
    for x in zero_nonzero:
        assert x[0]==x[2]
        assert x[1]==x[3]
        assert x[0]==-x[1]

    # On W, Gram in basis u,v is scalar.
    gram_W=[
        [dot(u,mv(H,u)), dot(u,mv(H,v))],
        [dot(v,mv(H,u)), dot(v,mv(H,v))],
    ]
    # u,v each have Euclidean squared length 2, and H=2I on W -> 4.
    assert gram_W==[[F(4),F(0)],[F(0),F(4)]]

    J=[[F(0),F(-1)],[F(1),F(0)]]
    # J preserves the induced W Gram.
    JT=transpose(J)
    assert mm(mm(JT,gram_W),J)==gram_W

    result={
        "status":"PASS",
        "transition_incidence_B":[[str(x) for x in row] for row in B],
        "state_gram_H":[[str(x) for x in row] for row in H],
        "small_integer_response_vectors_checked":checked,
        "nonzero_null_vectors_in_grid":len(zero_nonzero),
        "sector_eigenvalues":{
            "constant":4,
            "alternating":0,
            "J_difference_plane":2,
        },
        "J_sector_gram":[[str(x) for x in row] for row in gram_W],
        "J_sector_positive_definite":True,
        "J_preserves_sector_gram":True,
        "claim":(
            "The event-first four-cycle itself supplies a canonical positive "
            "incidence Gram form. Restricted to the generated quarter-turn "
            "difference sector, this form is proportional to the identity and "
            "is exactly J-invariant."
        ),
        "gtrcm_consequence":(
            "A positive phase-sector geometry can be downstream of event "
            "incidence rather than independently postulated. This weakens the "
            "input needed by the R64 norm bridge, but does not make the norm a "
            "physical probability."
        ),
        "remaining_gap":(
            "Why this incidence-derived quadratic response is the physically "
            "relevant history/decoherence response, how sectors compose, and "
            "why null/positive quotienting has quantum meaning remain OPEN."
        ),
        "not_claimed":[
            "H is a Hilbert-space inner product on fundamental states",
            "the alternating null mode is physically forbidden",
            "Born probability follows",
            "complex quantum mechanics is fully derived",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
