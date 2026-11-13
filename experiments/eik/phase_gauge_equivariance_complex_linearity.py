#!/usr/bin/env python3
r"""Eik R85 — phase-gauge equivariance forces complex-linear dynamics.

Setup
-----
Let V=R^(2m) carry local complex structure J with J^2=-I, blockwise quarter
turns.

Suppose a real-linear physical transformation T must respect/gauge-commute with
the generated common phase:

    T J = J T.

This is exactly the condition that T be complex-linear relative to J.

Dimension test
--------------
A general real 2m x 2m matrix has 4m^2 parameters.
The commutation constraints reduce the solution space to real dimension

    2m^2,

which is exactly the real dimension of an arbitrary complex m x m matrix.

Explicit representation
-----------------------
With coordinates grouped as (x1,y1,x2,y2,...), any complex matrix
    C = A + i B
acts by the real block matrix whose (r,s) 2x2 block is

    [[ A_rs, -B_rs],
     [ B_rs,  A_rs]].

These matrices commute with J, and every real matrix commuting with J has this
form.

Thus if common phase is genuinely gauge-like and physical linear dynamics is
equivariant under it, complex-linearity follows rather than being separately
postulated.

Status: standard real/complex linear algebra / exact DER / DEM / conditional
GTRCM bridge.
"""

from fractions import Fraction as F
import json


def J_blocks(m):
    n=2*m
    J=[[F(0) for _ in range(n)] for _ in range(n)]
    for k in range(m):
        i=2*k
        J[i][i+1]=F(-1)
        J[i+1][i]=F(1)
    return J


def matmul(A,B):
    return [
        [sum((A[i][k]*B[k][j] for k in range(len(B))),F(0))
         for j in range(len(B[0]))]
        for i in range(len(A))
    ]


def msub(A,B):
    return [[A[i][j]-B[i][j] for j in range(len(A[0]))]
            for i in range(len(A))]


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


def commutator_constraint_matrix(m):
    n=2*m
    J=J_blocks(m)
    # Unknown T has n^2 basis matrices E_ab.
    columns=[]
    for a in range(n):
        for b in range(n):
            E=[[F(0) for _ in range(n)] for _ in range(n)]
            E[a][b]=F(1)
            C=msub(matmul(E,J),matmul(J,E))
            columns.append([x for row in C for x in row])

    # Convert column images to row equations.
    rows=[]
    for coord in range(n*n):
        row=[columns[col][coord] for col in range(n*n)]
        if any(x!=0 for x in row):
            rows.append(row)
    return rows


def complex_block_real(A,B):
    m=len(A)
    n=2*m
    T=[[F(0) for _ in range(n)] for _ in range(n)]
    for r in range(m):
        for s in range(m):
            a=A[r][s]
            b=B[r][s]
            i=2*r
            j=2*s
            T[i][j]=a
            T[i][j+1]=-b
            T[i+1][j]=b
            T[i+1][j+1]=a
    return T


def verify():
    cases=[]
    for m in (1,2,3,4):
        n=2*m
        rows=commutator_constraint_matrix(m)
        rank=rank_rational(rows)
        unknowns=n*n
        dim=unknowns-rank
        expected=2*m*m
        assert dim==expected

        # Exact explicit complex matrices over a deterministic rational family.
        A=[[F((r+1)*(s+2),7) for s in range(m)] for r in range(m)]
        B=[[F((r+2)-(s+1),5) for s in range(m)] for r in range(m)]
        T=complex_block_real(A,B)
        J=J_blocks(m)
        assert matmul(T,J)==matmul(J,T)

        cases.append({
            "complex_dimension_m":m,
            "real_vector_dimension":n,
            "all_real_linear_parameters":unknowns,
            "commutation_constraint_rank":rank,
            "phase_equivariant_solution_dimension":dim,
            "complex_matrix_real_parameter_dimension":expected,
        })

    result={
        "status":"PASS",
        "cases":cases,
        "condition":"T J = J T",
        "claim":(
            "For a generated complex structure J, real-linear dynamics that is "
            "equivariant under the phase generator is exactly complex-linear. "
            "The solution-space dimension is 2m^2, matching arbitrary complex "
            "m x m matrices."
        ),
        "gtrcm_consequence":(
            "R84's missing compatibility can follow conditionally from phase "
            "gauge symmetry itself: if common phase relabeling is physically "
            "selectively indifferent and linear regime dynamics respects that "
            "indifference, complex-linearity is not an extra postulate."
        ),
        "remaining_gap":(
            "GTRCM still must generate the linear regime, the phase gauge "
            "indifference, inner-product/positivity structure, and why allowed "
            "dynamics is unitary/CP in the relevant regimes."
        ),
        "not_claimed":[
            "all fundamental dynamics is linear",
            "phase gauge symmetry is fully generated from P0-P11",
            "unitarity follows from complex linearity",
            "Born probability is derived by this result alone",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
