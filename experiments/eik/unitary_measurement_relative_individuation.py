#!/usr/bin/env python3
r"""Eik R66 — unitary measurement gives relative record individuation without collapse.

Framework ASSUMED
-----------------
Standard two-qubit quantum mechanics + Born conditioning.

System S starts in |+> and record R in |0>:

    |Psi_0> = (|00> + |10>)/sqrt(2).

Measurement interaction is CNOT with S as control and R as target:

    |Psi_1> = (|00> + |11>)/sqrt(2).

No collapse is inserted.

Results
-------
1. The global post-measurement state remains PURE and coherent.
2. Record alternatives R=0 and R=1 are orthogonal.
3. Conditional on physical record R=0, system state is definitely S=0.
4. Conditional on physical record R=1, system state is definitely S=1.
5. Each record has weight/probability 1/2.
6. Applying the same CNOT again reverses the measurement exactly:
       |Psi_1> -> |Psi_0>.
   Thus record individuation can be real, operative and transient without
   fundamental irreversibility.

GTRCM reading
-------------
A measurement interaction can create two orthogonal relation/record sectors.
Within each sector, a definite system-record relation exists "for" that record.
The global unitary representation need not select one sector by collapse.

This does NOT decide whether phenomenally there is one outcome, many relative
outcomes, collapse, hidden variables, or another completion. It only shows that
"definite relative record" and "global collapse" are logically distinct.

Status: standard QM REP / exact density-matrix DEM / GTRCM interpretation.
"""

from fractions import Fraction as F
import json

N=4
Mat=tuple[tuple[F,...],...]


def zero()->list[list[F]]:
    return [[F(0) for _ in range(N)] for _ in range(N)]


def mat_tuple(A)->Mat:
    return tuple(tuple(row) for row in A)


def mmul(A:Mat,B:Mat)->Mat:
    return tuple(
        tuple(
            sum((A[i][k]*B[k][j] for k in range(N)),F(0))
            for j in range(N)
        )
        for i in range(N)
    )


def transpose(A:Mat)->Mat:
    return tuple(tuple(A[j][i] for j in range(N)) for i in range(N))


def trace(A:Mat)->F:
    return sum((A[i][i] for i in range(N)),F(0))


def scale(q:F,A:Mat)->Mat:
    return tuple(tuple(q*x for x in row) for row in A)


def add(A:Mat,B:Mat)->Mat:
    return tuple(
        tuple(A[i][j]+B[i][j] for j in range(N))
        for i in range(N)
    )


# Initial rho = |+0><+0|, basis 00,01,10,11.
A=zero()
for i in (0,2):
    for j in (0,2):
        A[i][j]=F(1,2)
RHO0=mat_tuple(A)

# CNOT S(control)->R(target): basis permutation 00->00,01->01,10->11,11->10.
CNOT:Mat=(
    (F(1),F(0),F(0),F(0)),
    (F(0),F(1),F(0),F(0)),
    (F(0),F(0),F(0),F(1)),
    (F(0),F(0),F(1),F(0)),
)

# Record projectors target R=0 / R=1.
PR0:Mat=(
    (F(1),F(0),F(0),F(0)),
    (F(0),F(0),F(0),F(0)),
    (F(0),F(0),F(1),F(0)),
    (F(0),F(0),F(0),F(0)),
)
PR1:Mat=(
    (F(0),F(0),F(0),F(0)),
    (F(0),F(1),F(0),F(0)),
    (F(0),F(0),F(0),F(0)),
    (F(0),F(0),F(0),F(1)),
)

# System projectors S=0 / S=1.
PS0:Mat=(
    (F(1),F(0),F(0),F(0)),
    (F(0),F(1),F(0),F(0)),
    (F(0),F(0),F(0),F(0)),
    (F(0),F(0),F(0),F(0)),
)
PS1:Mat=(
    (F(0),F(0),F(0),F(0)),
    (F(0),F(0),F(0),F(0)),
    (F(0),F(0),F(1),F(0)),
    (F(0),F(0),F(0),F(1)),
)


def conjugate(U:Mat,rho:Mat)->Mat:
    return mmul(mmul(U,rho),transpose(U))


def purity(rho:Mat)->F:
    return trace(mmul(rho,rho))


def prob(rho:Mat,P:Mat)->F:
    return trace(mmul(rho,P))


def condition(rho:Mat,P:Mat)->Mat:
    p=prob(rho,P)
    assert p>0
    return scale(F(1,1)/p, mmul(mmul(P,rho),P))


def verify():
    assert trace(RHO0)==1
    assert purity(RHO0)==1
    assert mmul(CNOT,CNOT)==tuple(
        tuple(F(int(i==j)) for j in range(N)) for i in range(N)
    )

    RHO1=conjugate(CNOT,RHO0)

    # Bell-state density matrix.
    expected=zero()
    for i in (0,3):
        for j in (0,3):
            expected[i][j]=F(1,2)
    assert RHO1==mat_tuple(expected)
    assert trace(RHO1)==1
    assert purity(RHO1)==1

    p0=prob(RHO1,PR0)
    p1=prob(RHO1,PR1)
    assert (p0,p1)==(F(1,2),F(1,2))

    c0=condition(RHO1,PR0)
    c1=condition(RHO1,PR1)

    # Relative system value is definite inside each record sector.
    assert prob(c0,PS0)==1
    assert prob(c0,PS1)==0
    assert prob(c1,PS0)==0
    assert prob(c1,PS1)==1

    # Records are exclusive projectors.
    zero_matrix=tuple(tuple(F(0) for _ in range(N)) for _ in range(N))
    assert mmul(PR0,PR1)==zero_matrix

    # Exact reversal.
    RHO2=conjugate(CNOT,RHO1)
    assert RHO2==RHO0

    result={
        "status":"PASS",
        "global_purity_before":str(purity(RHO0)),
        "global_purity_after_measurement":str(purity(RHO1)),
        "record_probabilities":{"R0":str(p0),"R1":str(p1)},
        "conditional_relations":{
            "R0":{"P(S0|R0)":"1","P(S1|R0)":"0"},
            "R1":{"P(S0|R1)":"0","P(S1|R1)":"1"},
        },
        "record_projectors_orthogonal":True,
        "measurement_exactly_reversible_by_same_CNOT":True,
        "claim":(
            "A unitary measurement interaction can create orthogonal physical "
            "record sectors with definite conditional system-record relations "
            "while the global state remains pure and uncollapsed. The record "
            "individuation can be exactly reversed if its physical trace has not "
            "become inaccessible."
        ),
        "gtrcm_consequence":(
            "Physical individuation of an outcome-for-a-record does not by "
            "itself imply a single global collapse. GTRCM can treat definite "
            "records as relational/relative facts inside the same dynamics. "
            "Whether one global JA must still be selected is an additional "
            "interpretive/physical question, not solved by record formation."
        ),
        "not_claimed":[
            "Everett interpretation is proved",
            "phenomenal experience branches",
            "macroscopic records are practically reversible",
            "decoherence alone solves the measurement problem",
            "Born has been generated from P0-P11",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
