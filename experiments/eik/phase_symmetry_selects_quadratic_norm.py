#!/usr/bin/env python3
r"""Eik R64 — quarter-turn phase symmetry selects a quadratic norm, conditionally.

Goal
----
Connect the earlier conditional complex structure J^2=-I and the R55-R63 phase
work to the norm-squared weights assumed in R58.

Assumed representation
----------------------
A phase sector is represented linearly on a real 2D plane with quarter-turn

    J = [[0,-1],
         [1, 0]].

Ask for a real symmetric quadratic response

    Q(x) = x^T M x

that is invariant under the physical quarter-turn:

    J^T M J = M.

Exact result:
for symmetric
    M=[[a,b],[b,c]]
invariance forces
    b=0, c=a,
so
    M=a I.

Positivity then gives a>=0. Up to one scale, the only positive symmetric
quadratic phase-invariant response is

    Q(x,y) = x^2 + y^2 = |z|^2.

Two independent phase planes
----------------------------
On R^4, impose:
- independent quarter-turn on plane 1;
- independent quarter-turn on plane 2;
- swap symmetry between the two otherwise equivalent planes.

The space of invariant symmetric quadratic forms is again one-dimensional:
    M=a I_4.

Without plane-swap symmetry, two independent scale coefficients survive.

Thus:
phase symmetry + linear real representation + quadratic response + equivalent
sector symmetry conditionally selects the Euclidean/Hermitian norm weight.
It does NOT yet make that weight probability.

Status: linear-algebra DER / exact DEM / conditional bridge / OPEN.
"""

from __future__ import annotations
from fractions import Fraction as F
import json


def matmul(A,B):
    return [
        [sum((A[i][k]*B[k][j] for k in range(len(B))),F(0))
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def transpose(A):
    return [list(row) for row in zip(*A)]


def basis_symmetric(n):
    out=[]
    labels=[]
    for i in range(n):
        for j in range(i,n):
            M=[[F(0) for _ in range(n)] for _ in range(n)]
            M[i][j]=F(1)
            M[j][i]=F(1)
            if i==j:
                M[i][j]=F(1)
            out.append(M)
            labels.append((i,j))
    return out,labels


def flatten(A):
    return [x for row in A for x in row]


def msub(A,B):
    return [[A[i][j]-B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


def conjugation_constraint(M,G):
    return msub(matmul(matmul(transpose(G),M),G),M)


def constraint_matrix(n,generators):
    basis,labels=basis_symmetric(n)
    rows=[]
    for G in generators:
        images=[flatten(conjugation_constraint(M,G)) for M in basis]
        # Each matrix entry gives a linear equation over basis coefficients.
        for coord in range(n*n):
            row=[images[k][coord] for k in range(len(basis))]
            if any(x!=0 for x in row):
                rows.append(row)
    return rows,labels


def rref_nullspace(A):
    A=[row[:] for row in A]
    if not A:
        return [],[]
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
        pivots.append(c)
        r+=1
        if r==m:
            break

    free=[c for c in range(n) if c not in pivots]
    basis=[]
    for f in free:
        v=[F(0)]*n
        v[f]=F(1)
        for row,p in enumerate(pivots):
            v[p]=-A[row][f]
        basis.append(v)
    return pivots,basis


def vector_to_matrix(v,labels,n):
    M=[[F(0) for _ in range(n)] for _ in range(n)]
    for coeff,(i,j) in zip(v,labels):
        M[i][j]+=coeff
        if i!=j:
            M[j][i]+=coeff
    return M


J=[
    [F(0),F(-1)],
    [F(1),F(0)],
]
I2=[
    [F(1),F(0)],
    [F(0),F(1)],
]


def blockdiag(A,B):
    na=len(A); nb=len(B)
    M=[[F(0) for _ in range(na+nb)] for _ in range(na+nb)]
    for i in range(na):
        for j in range(na):
            M[i][j]=A[i][j]
    for i in range(nb):
        for j in range(nb):
            M[na+i][na+j]=B[i][j]
    return M


J1=blockdiag(J,I2)
J2=blockdiag(I2,J)

SWAP_PLANES=[
    [F(0),F(0),F(1),F(0)],
    [F(0),F(0),F(0),F(1)],
    [F(1),F(0),F(0),F(0)],
    [F(0),F(1),F(0),F(0)],
]


def identity(n):
    return [[F(int(i==j)) for j in range(n)] for i in range(n)]


def proportional_to_identity(M):
    n=len(M)
    diag=M[0][0]
    return all(
        M[i][j]==(diag if i==j else 0)
        for i in range(n) for j in range(n)
    )


def verify():
    # 2D.
    A2,labels2=constraint_matrix(2,[J])
    piv2,null2=rref_nullspace(A2)
    assert len(null2)==1
    M2=vector_to_matrix(null2[0],labels2,2)
    assert proportional_to_identity(M2)

    # 4D with independent phases but no plane swap -> two scales.
    A4ind,labels4=constraint_matrix(4,[J1,J2])
    _,null4ind=rref_nullspace(A4ind)
    assert len(null4ind)==2
    M4ind=[vector_to_matrix(v,labels4,4) for v in null4ind]

    # Add plane equivalence -> one overall scale.
    A4,labels4=constraint_matrix(4,[J1,J2,SWAP_PLANES])
    _,null4=rref_nullspace(A4)
    assert len(null4)==1
    M4=vector_to_matrix(null4[0],labels4,4)
    assert proportional_to_identity(M4)

    result={
        "status":"PASS",
        "2D_symmetric_form_parameters":3,
        "2D_invariant_form_dimension":len(null2),
        "2D_invariant_basis":M2,
        "4D_independent_phase_invariant_dimension_without_plane_swap":len(null4ind),
        "4D_independent_phase_invariant_bases":M4ind,
        "4D_with_equivalent_plane_swap_dimension":len(null4),
        "4D_with_swap_invariant_basis":M4,
        "claim":(
            "In a real linear phase-plane representation, invariance under a "
            "quarter-turn already forces every symmetric quadratic response to "
            "be proportional to the Euclidean norm. For two phase planes, "
            "independent phase symmetry leaves one scale per plane; symmetry "
            "between equivalent planes reduces this to one overall norm scale."
        ),
        "gtrcm_consequence":(
            "If GTRCM genuinely generates a linear J^2=-I phase sector and a "
            "positive quadratic response, norm-squared weight is not an extra "
            "arbitrary function: phase symmetry fixes its form up to scale. "
            "R58 can then conditionally convert that additive weight into Born "
            "probability via passive refinement consistency."
        ),
        "not_claimed":[
            "linearity is derived",
            "quadratic response is derived",
            "all quantum amplitudes decompose into equivalent 2D planes",
            "the invariant norm is already probability",
            "Born or Hilbert space is fully generated",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True,default=str))
    return result


if __name__=="__main__":
    verify()
