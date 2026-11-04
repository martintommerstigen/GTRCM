#!/usr/bin/env python3
r"""Eik R82 — balanced local phase composition yields the complex tensor product.

Motivation
----------
R51 showed that naive REAL tensor composition has extra global degrees and fails
local tomography. R54 showed those degrees may still be dynamically accessible,
so accessibility alone does not select complex QM.

R63–R64 supply a different conditional ingredient:
each local sector may carry a generated complex structure J with

    J^2 = -I.

Composition question
--------------------
Start with real vector spaces
    V ~= R^(2m), W ~= R^(2n)
with block-diagonal local complex structures J_V, J_W.

The raw real tensor product has dimension
    dim_R(V tensor_R W) = 4mn.

If multiplication by the SAME phase scalar is representation-independent across
the tensor sign, impose the balancing relation

    (J_V v) tensor w  ~  v tensor (J_W w).

Equivalently quotient by the span R of
    (J_V tensor I - I tensor J_W)(v tensor w).

Exact result
------------
For m,n tested:
    rank(R) = 2mn
    quotient real dimension = 4mn - 2mn = 2mn.

That is exactly the real dimension of
    C^m tensor_C C^n ~= C^(mn).

Moreover J_V tensor I and I tensor J_W become the SAME operator on the quotient,
and the induced J squares to -I.

Thus complex tensor composition can be characterized as real tensor composition
balanced by local phase equivalence.

Status: standard balanced-tensor linear algebra / exact DER / DEM / OPEN
physical principle.
"""

from fractions import Fraction as F
import json


def identity(n):
    return [[F(int(i==j)) for j in range(n)] for i in range(n)]


def J_blocks(k):
    n=2*k
    M=[[F(0) for _ in range(n)] for _ in range(n)]
    for b in range(k):
        i=2*b
        M[i][i+1]=F(-1)
        M[i+1][i]=F(1)
    return M


def kron(A,B):
    return [
        [A[i][j]*B[k][l]
         for j in range(len(A[0]))
         for l in range(len(B[0]))]
        for i in range(len(A))
        for k in range(len(B))
    ]


def msub(A,B):
    return [[A[i][j]-B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def matmul(A,B):
    return [
        [sum((A[i][k]*B[k][j] for k in range(len(B))),F(0))
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def rank_rational(A):
    A=[row[:] for row in A]
    if not A:
        return 0
    m=len(A); n=len(A[0])
    r=0
    for c in range(n):
        pivot=next((i for i in range(r,m) if A[i][c]!=0),None)
        if pivot is None:
            continue
        A[r],A[pivot]=A[pivot],A[r]
        p=A[r][c]
        A[r]=[x/p for x in A[r]]
        for i in range(m):
            if i!=r and A[i][c]!=0:
                f=A[i][c]
                A[i]=[A[i][j]-f*A[r][j] for j in range(n)]
        r+=1
        if r==m:
            break
    return r


def transpose(A):
    return [list(row) for row in zip(*A)]


def nullspace(A):
    """Basis vectors x with A x=0."""
    A=[row[:] for row in A]
    if not A:
        return []
    m=len(A); n=len(A[0])
    pivots=[]
    r=0
    for c in range(n):
        pivot=next((i for i in range(r,m) if A[i][c]!=0),None)
        if pivot is None:
            continue
        A[r],A[pivot]=A[pivot],A[r]
        p=A[r][c]
        A[r]=[x/p for x in A[r]]
        for i in range(m):
            if i!=r and A[i][c]!=0:
                f=A[i][c]
                A[i]=[A[i][j]-f*A[r][j] for j in range(n)]
        pivots.append(c); r+=1
        if r==m: break
    free=[c for c in range(n) if c not in pivots]
    out=[]
    for f in free:
        v=[F(0)]*n
        v[f]=F(1)
        for row,p in enumerate(pivots):
            v[p]=-A[row][f]
        out.append(v)
    return out


def verify():
    cases=[]

    for m in (1,2,3):
        for n in (1,2,3):
            JV=J_blocks(m)
            JW=J_blocks(n)
            IV=identity(2*m)
            IW=identity(2*n)

            JL=kron(JV,IW)
            JR=kron(IV,JW)
            D=msub(JL,JR)

            raw_dim=4*m*n
            relation_rank=rank_rational(D)
            quotient_dim=raw_dim-relation_rank

            assert relation_rank==2*m*n
            assert quotient_dim==2*m*n

            # J_L^2=-I already on raw tensor, hence also on quotient.
            Iraw=identity(raw_dim)
            JL2=matmul(JL,JL)
            assert JL2==[[-Iraw[i][j] for j in range(raw_dim)]
                         for i in range(raw_dim)]

            # In quotient JL-JR is zero by definition. To verify compatibility,
            # every linear functional annihilating relation image sees JL=JR.
            # Left-nullspace of D (vectors ell with ell^T D=0) has quotient-dual
            # dimension 2mn.
            left_null=nullspace(transpose(D))
            assert len(left_null)==quotient_dim
            for ell in left_null:
                # ell^T D = 0
                for col in range(raw_dim):
                    val=sum((ell[row]*D[row][col]
                             for row in range(raw_dim)),F(0))
                    assert val==0

            cases.append({
                "complex_dims":[m,n],
                "real_dims":[2*m,2*n],
                "raw_real_tensor_dim":raw_dim,
                "balancing_relation_rank":relation_rank,
                "balanced_quotient_real_dim":quotient_dim,
                "expected_complex_tensor_real_dim":2*m*n,
                "quotient_dual_dimension":len(left_null),
            })

    result={
        "status":"PASS",
        "cases":cases,
        "relation":"(J_V v)⊗w ~ v⊗(J_W w)",
        "claim":(
            "Real tensor composition of locally complex sectors becomes exactly "
            "the complex tensor-product dimension when one quotients by the "
            "physical equivalence that the same phase scalar may be carried by "
            "either tensor factor. The induced local complex structures agree "
            "on the balanced quotient."
        ),
        "gtrcm_consequence":(
            "A possible complex-QM selector is composition itself: if GTRCM "
            "generates local phase structures J and makes transfer of a common "
            "phase across a composite boundary selectively indifferent, the "
            "natural composite is balanced over C rather than the larger naive "
            "real tensor product. This attacks the extra real-QM global degree "
            "without postulating local tomography directly."
        ),
        "open_physical_principle":(
            "Why should common phase relocation across factors be physically "
            "indifferent? This must follow from generated relational phase/gauge "
            "structure, not be adopted only because it reproduces complex QM."
        ),
        "not_claimed":[
            "Hilbert inner products are generated",
            "Born probability is generated",
            "all physical composition is ordinary tensor product",
            "quaternionic alternatives are excluded",
            "the balancing principle follows from P0-P11",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
