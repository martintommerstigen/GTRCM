#!/usr/bin/env python3
r"""Eik R57 — cross-scale isometry forces relative phase-step scaling.

Setup
-----
At level n the phase graph is a cycle C_{2^n}. Let every primitive edge at
that level have an a priori unknown positive length ell_n.

Refinement embeds
    k -> 2k
from C_{2^n} into C_{2^(n+1)}.

A pair of adjacent OLD phase states differs by one coarse edge. After embedding,
the same pair is separated by exactly TWO fine edges.

If refinement is required to preserve operational distance, then

    ell_n = 2 * ell_{n+1}

hence recursively

    ell_n = L / 2^n

for one arbitrary overall circumference scale L.

Consequences
------------
- relative halving is not an independent metric postulate once exact
  cross-scale isometry is required;
- every level has the same total circumference
      2^n * ell_n = L;
- the remaining overall L is just one scale/unit choice for the phase metric;
  changing L>0 does not change the topology or group completion.

This reduces, but does not remove, R56's physical assumptions: why the nested
cycle grammar exists and why refinement should preserve this operational metric
are still OPEN.

Status: elementary metric/group DER / exact DEM / OPEN.
"""

from fractions import Fraction as F
import json

MIN_N=2
MAX_N=16


def verify():
    # Set an arbitrary rational overall circumference. The recurrence should
    # force every edge length.
    L=F(7,3)
    ell={n:L/F(1<<n) for n in range(MIN_N,MAX_N+1)}

    recurrence_checks=0
    circumference_checks=0
    for n in range(MIN_N,MAX_N):
        assert ell[n] == 2*ell[n+1]
        recurrence_checks+=1

    for n in range(MIN_N,MAX_N+1):
        assert (1<<n)*ell[n] == L
        circumference_checks+=1

    # Solve recurrence from an arbitrary starting ell_2 without presupposing L.
    ell2=F(5,11)
    generated={MIN_N:ell2}
    for n in range(MIN_N,MAX_N):
        generated[n+1]=generated[n]/2

    inferred_L=(1<<MIN_N)*ell2
    for n in range(MIN_N,MAX_N+1):
        assert generated[n] == inferred_L/F(1<<n)

    # Any positive rescaling c multiplies all distances but leaves zero/nonzero
    # neighbourhood structure and normalized ratios unchanged.
    scales=(F(1,10),F(1),F(37,5))
    normalized={}
    for c in scales:
        lengths={n:c*generated[n] for n in generated}
        ratios=[
            lengths[n+1]/lengths[n]
            for n in range(MIN_N,MAX_N)
        ]
        assert all(r==F(1,2) for r in ratios)
        normalized[str(c)]={
            "circumference":str((1<<MIN_N)*lengths[MIN_N]),
            "refinement_ratio":"1/2",
        }

    result={
        "status":"PASS",
        "levels":[MIN_N,MAX_N],
        "recurrence_checks":recurrence_checks,
        "constant_circumference_checks":circumference_checks,
        "distance_preserving_refinement_forces":"ell_(n+1) = ell_n / 2",
        "general_solution":"ell_n = L / 2^n",
        "arbitrary_example_L":str(L),
        "independently_inferred_L_from_ell2":str(inferred_L),
        "positive_overall_rescalings_checked":normalized,
        "claim":(
            "Given the nested C_{2^n} phase grammar and exact isometric "
            "refinement, the relative metric scaling is forced: each finer "
            "primitive phase step has half the previous operational length. "
            "Only one overall circumference/unit L remains free."
        ),
        "gtrcm_consequence":(
            "R56 need not separately assume the 1/2^n edge scaling if GTRCM can "
            "justify exact preservation of operational distinguishability across "
            "phase refinements. The continuous circle completion then needs only "
            "the cycle/refinement grammar plus one irrelevant overall metric unit."
        ),
        "not_claimed":[
            "isometric phase refinement follows from P0-P11",
            "the phase-cycle grammar is generated",
            "electromagnetic coupling strength is L",
            "U(1) gauge dynamics or Born rule is derived",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
