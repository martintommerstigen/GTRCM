#!/usr/bin/env python3
r"""Eik R68 — record proliferation moves the interference closure outward.

Framework ASSUMED
-----------------
Standard unitary three-qubit quantum mechanics.

Qubits:
    S = measured system
    F = friend/first record
    M = additional memory/provenance register

Start AFTER the first S->F measurement, with M ready:

    |Psi_SF,M> = (|000> + |110>)/sqrt(2).

Here S and F have perfect Z-record correlation and the joint S-F interference
observable X_S X_F is sharp +1.

Now physically copy the friend record into M with CNOT F->M:

    (|000> + |110>)/sqrt(2)
      ->
    (|000> + |111>)/sqrt(2).

Results:
- Z_F Z_M becomes a perfect extra record correlation;
- the reduced S-F state loses its observable X_S X_F coherence:
      <X_S X_F> : 1 -> 0
  and purity(SF): 1 -> 1/2;
- the FULL S-F-M process remains pure;
- global coherence is still present as
      <X_S X_F X_M> = 1;
- applying the same CNOT F->M again erases the extra record and restores the
  S-F interference exactly.

GTRCM reading
-------------
The historical record did not create a past container or destroy global
information. It changed which physical closure is large enough to access the
coherence. Once M carries provenance, an observer confined to S+F is genuinely
blind to a difference still available to S+F+M.

Status: standard QM REP / exact density-matrix DEM / GTRCM interpretation.
"""

from fractions import Fraction as F
import json

DIM=8
Mat=tuple[tuple[F,...],...]

I2=((F(1),F(0)),(F(0),F(1)))
X=((F(0),F(1)),(F(1),F(0)))
Z=((F(1),F(0)),(F(0),F(-1)))


def kron(A,B):
    return tuple(
        tuple(A[i][j]*B[k][l]
              for j in range(len(A[0]))
              for l in range(len(B[0])))
        for i in range(len(A))
        for k in range(len(B))
    )


def mmul(A,B):
    return tuple(
        tuple(
            sum((A[i][k]*B[k][j] for k in range(len(B))),F(0))
            for j in range(len(B[0]))
        )
        for i in range(len(A))
    )


def transpose(A):
    return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A[0])))


def trace(A):
    return sum((A[i][i] for i in range(len(A))),F(0))


def purity(A):
    return trace(mmul(A,A))


def expectation(rho,O):
    return trace(mmul(rho,O))


def permutation_matrix(mapping):
    M=[[F(0) for _ in range(DIM)] for _ in range(DIM)]
    for old,new in enumerate(mapping):
        M[new][old]=F(1)
    return tuple(tuple(row) for row in M)


def bits(i):
    return ((i>>2)&1,(i>>1)&1,i&1)


def index(s,f,m):
    return (s<<2)|(f<<1)|m


def cnot_F_to_M_map():
    out=[]
    for i in range(DIM):
        s,f,m=bits(i)
        out.append(index(s,f,m^f))
    return tuple(out)


CNOT_FM=permutation_matrix(cnot_F_to_M_map())

# Operators.
XXI=kron(kron(X,X),I2)
XXX=kron(kron(X,X),X)
ZZI=kron(kron(Z,Z),I2)
IZZ=kron(kron(I2,Z),Z)


def conjugate(U,rho):
    return mmul(mmul(U,rho),transpose(U))


def partial_trace_M(rho):
    # 4x4 SF reduced density.
    out=[[F(0) for _ in range(4)] for _ in range(4)]
    for sf1 in range(4):
        s1=(sf1>>1)&1
        f1=sf1&1
        for sf2 in range(4):
            s2=(sf2>>1)&1
            f2=sf2&1
            out[sf1][sf2]=sum(
                (
                    rho[index(s1,f1,m)][index(s2,f2,m)]
                    for m in (0,1)
                ),
                F(0),
            )
    return tuple(tuple(row) for row in out)


def make_initial_rho():
    # (|000>+|110>)(...)/2
    support=(index(0,0,0),index(1,1,0))
    A=[[F(0) for _ in range(DIM)] for _ in range(DIM)]
    for i in support:
        for j in support:
            A[i][j]=F(1,2)
    return tuple(tuple(row) for row in A)


def verify():
    rho0=make_initial_rho()
    assert trace(rho0)==1
    assert purity(rho0)==1

    sf0=partial_trace_M(rho0)
    assert purity(sf0)==1

    assert expectation(rho0,ZZI)==1
    assert expectation(rho0,XXI)==1
    assert expectation(rho0,IZZ)==0

    rho1=conjugate(CNOT_FM,rho0)
    assert trace(rho1)==1
    assert purity(rho1)==1

    sf1=partial_trace_M(rho1)
    assert purity(sf1)==F(1,2)

    # Record has proliferated.
    assert expectation(rho1,ZZI)==1
    assert expectation(rho1,IZZ)==1

    # Old smaller-boundary interference is gone, full closure retains it.
    assert expectation(rho1,XXI)==0
    assert expectation(rho1,XXX)==1

    # Exact erasure/reversal of the added provenance record.
    rho2=conjugate(CNOT_FM,rho1)
    assert rho2==rho0
    assert expectation(rho2,XXI)==1
    assert purity(partial_trace_M(rho2))==1

    result={
        "status":"PASS",
        "global_purity_before_extra_record":str(purity(rho0)),
        "global_purity_after_extra_record":str(purity(rho1)),
        "SF_reduced_purity_before":str(purity(sf0)),
        "SF_reduced_purity_after":str(purity(sf1)),
        "record_correlations_after":{
            "<Z_S Z_F>":str(expectation(rho1,ZZI)),
            "<Z_F Z_M>":str(expectation(rho1,IZZ)),
        },
        "interference":{
            "<X_S X_F>_before":str(expectation(rho0,XXI)),
            "<X_S X_F>_after":str(expectation(rho1,XXI)),
            "<X_S X_F X_M>_after":str(expectation(rho1,XXX)),
        },
        "extra_record_exactly_reversible":rho2==rho0,
        "claim":(
            "Proliferating a physical record can move coherence outside a "
            "smaller operational boundary without destroying it globally. "
            "After M records F, S+F alone loses interference access while "
            "S+F+M retains a sharp global interference relation."
        ),
        "gtrcm_consequence":(
            "History/provenance can be current relational structure that changes "
            "the minimum closure required to recover a distinction. Cross-"
            "perspective comparison is therefore not free metadata joining: "
            "additional records physically alter what smaller individuations can "
            "access."
        ),
        "not_claimed":[
            "macroscopic decoherence is exactly this three-qubit model",
            "global coherence is practically recoverable after environmental spread",
            "phenomenal facts are quantum records",
            "single-global-outcome selection is solved",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
