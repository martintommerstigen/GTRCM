#!/usr/bin/env python3
r"""Eik R70 — decoherence without an environmental record.

Framework ASSUMED
-----------------
Standard two-qubit quantum mechanics.

System S starts in |+><+|.

Interaction is controlled-Z:
    |0><0|_S ⊗ I_E + |1><1|_S ⊗ Z_E.

Compare two environment preparations.

HOT / symmetric environment:
    rho_E = I/2.

Then the controlled-Z completely dephases S because
    Tr(Z rho_E)=0.

But the environment carries NO pointer record:
    conditioned on S=0: rho_E^0 = I/2
    conditioned on S=1: rho_E^1 = Z(I/2)Z = I/2.

So:
    S coherence: 1 -> 0
    environment record distinguishability: 0.

PURE asymmetric control:
    rho_E = |+><+|.

Conditioned environment states:
    |+>  for S=0
    |->  for S=1,
which are orthogonal.

The same controlled-Z also completely dephases S, but now E is a perfect
pointer witness.

Thus identical system decoherence can coexist with radically different
environmental record structure.

Status: standard QM REP / exact density-matrix DEM / GTRCM interpretation.
"""

from fractions import Fraction as F
import json

Mat2=tuple[tuple[F,F],tuple[F,F]]
Mat4=tuple[tuple[F,...],...]

I2:Mat2=((F(1),F(0)),(F(0),F(1)))
Z:Mat2=((F(1),F(0)),(F(0),F(-1)))
PLUS:Mat2=((F(1,2),F(1,2)),(F(1,2),F(1,2)))
MINUS:Mat2=((F(1,2),F(-1,2)),(F(-1,2),F(1,2)))
MIXED:Mat2=((F(1,2),F(0)),(F(0),F(1,2)))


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


def kron(A,B):
    return tuple(
        tuple(A[i][j]*B[k][l]
              for j in range(len(A[0]))
              for l in range(len(B[0])))
        for i in range(len(A))
        for k in range(len(B))
    )


def conjugate(U,rho):
    return mmul(mmul(U,rho),transpose(U))


def purity(rho):
    return trace(mmul(rho,rho))


def partial_trace_E(rho:Mat4)->Mat2:
    out=[[F(0),F(0)],[F(0),F(0)]]
    for s1 in (0,1):
        for s2 in (0,1):
            out[s1][s2]=sum(
                (rho[2*s1+e][2*s2+e] for e in (0,1)),
                F(0),
            )
    return tuple(tuple(row) for row in out)  # type: ignore


def partial_trace_S(rho:Mat4)->Mat2:
    out=[[F(0),F(0)],[F(0),F(0)]]
    for e1 in (0,1):
        for e2 in (0,1):
            out[e1][e2]=sum(
                (rho[2*s+e1][2*s+e2] for s in (0,1)),
                F(0),
            )
    return tuple(tuple(row) for row in out)  # type: ignore


CZ:Mat4=(
    (F(1),F(0),F(0),F(0)),
    (F(0),F(1),F(0),F(0)),
    (F(0),F(0),F(1),F(0)),
    (F(0),F(0),F(0),F(-1)),
)


def conditioned_environment(rhoE:Mat2, system_value:int)->Mat2:
    # Under controlled-Z, system 0 applies I, system 1 applies Z.
    U=I2 if system_value==0 else Z
    return conjugate(U,rhoE)


def overlap_hs(A:Mat2,B:Mat2)->F:
    return trace(mmul(A,B))


def verify_case(rhoE:Mat2):
    rho0=kron(PLUS,rhoE)
    rho1=conjugate(CZ,rho0)
    rhoS=partial_trace_E(rho1)
    rhoEout=partial_trace_S(rho1)

    e0=conditioned_environment(rhoE,0)
    e1=conditioned_environment(rhoE,1)

    return {
        "rhoS":rhoS,
        "rhoEout":rhoEout,
        "conditional_E0":e0,
        "conditional_E1":e1,
        "conditional_equal":e0==e1,
        "conditional_HS_overlap":overlap_hs(e0,e1),
        "global_purity":purity(rho1),
    }


def verify():
    hot=verify_case(MIXED)
    pure=verify_case(PLUS)

    # Both completely dephase S.
    assert hot["rhoS"]==MIXED
    assert pure["rhoS"]==MIXED

    # Hot environment carries no conditional record.
    assert hot["conditional_equal"]
    assert hot["conditional_E0"]==MIXED
    assert hot["conditional_E1"]==MIXED

    # Pure environment carries orthogonal |+>,|-> records.
    assert not pure["conditional_equal"]
    assert pure["conditional_E0"]==PLUS
    assert pure["conditional_E1"]==MINUS
    assert pure["conditional_HS_overlap"]==0

    # Same system output, different environment record structure.
    assert hot["rhoS"]==pure["rhoS"]

    # Expected purity distinction: hot initial joint state mixed, pure control
    # joint state pure. This is fine; the comparison concerns equal S dephasing.
    assert hot["global_purity"]==F(1,2)
    assert pure["global_purity"]==1

    result={
        "status":"PASS",
        "system_initial":"|+><+|",
        "interaction":"controlled-Z",
        "system_after_hot_environment":"I/2",
        "system_after_pure_environment":"I/2",
        "same_complete_system_decoherence":True,
        "hot_environment":{
            "initial":"I/2",
            "conditional_record_states_equal":True,
            "conditional_HS_overlap":str(hot["conditional_HS_overlap"]),
            "pointer_record_available":False,
        },
        "pure_environment_control":{
            "initial":"|+><+|",
            "conditional_records":"|+>, |->",
            "conditional_record_states_equal":False,
            "conditional_HS_overlap":str(pure["conditional_HS_overlap"]),
            "pointer_record_available":True,
        },
        "claim":(
            "Complete decoherence of the system does not imply that the "
            "environment contains a distinguishable pointer record. The same "
            "reduced system state can arise with zero local environmental "
            "witness or with a perfect orthogonal witness."
        ),
        "gtrcm_consequence":(
            "Loss of coherence/access for one individuation, physical provenance "
            "in another subsystem, and public/collective individuation are three "
            "different physical claims. GTRCM must not infer a new fact merely "
            "from reduced-state decoherence."
        ),
        "not_claimed":[
            "the maximally mixed environment is a realistic thermal bath model",
            "environment records are sufficient for phenomenal facts",
            "decoherence never creates objective records",
            "Born or collapse is derived",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
