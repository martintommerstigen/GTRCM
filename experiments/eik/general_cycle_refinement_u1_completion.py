#!/usr/bin/env python3
"""Eik R93 — U(1) completion does not require dyadic refinement.

R55-R57 used
    C4 -> C8 -> C16 -> ...
with factor 2 at every refinement.

This is unnecessarily specific.

Let level j have a cycle C_{N_j}.  Choose any homogeneous integer refinement
factor r_j >= 2:
    N_{j+1} = r_j N_j
and embed old phase k as
    k -> r_j k.

Give each primitive edge length ell_j. Exact preservation of old operational
distances forces
    ell_{j+1} = ell_j / r_j.

Hence total circumference remains constant:
    N_j ell_j = L.

If N_j -> infinity, mesh ell_j -> 0. The nested rational phase sets are dense
in a circle of circumference L, and the metric completion is R/Z ~ U(1)
after unit normalization.

The choice r_j=2 is therefore not physically necessary for the topology.

Status: elementary cyclic group/metric completion DER / exact DEM / OPEN.
"""

from __future__ import annotations
from fractions import Fraction as F
import json

SEQUENCES = {
    "dyadic": [2,2,2,2,2],
    "triadic": [3,3,3,3],
    "mixed_2_3_5": [2,3,5,2],
    "mixed_5_2_3": [5,2,3,4],
}

N0 = 4
L = F(7,3)


def circle_distance(N:int,k:int,l:int,ell:F)->F:
    delta=abs(k-l)%N
    steps=min(delta,N-delta)
    return steps*ell


def verify_sequence(factors):
    Ns=[N0]
    ells=[L/F(N0)]

    isometry_checks=0
    max_meshes=[]

    for r in factors:
        N=Ns[-1]
        ell=ells[-1]
        N2=N*r
        ell2=ell/F(r)

        # Old points embed k -> r*k. Exact pairwise isometry.
        for k in range(N):
            for l in range(N):
                d0=circle_distance(N,k,l,ell)
                d1=circle_distance(N2,r*k,r*l,ell2)
                assert d0==d1
                isometry_checks+=1

        assert N*ell==L
        assert N2*ell2==L

        # Every fine point is at most floor(r/2) fine steps from an embedded
        # old point. Record the exact worst error.
        embedded={r*k for k in range(N)}
        errors=[]
        for x in range(N2):
            err=min(circle_distance(N2,x,y,ell2) for y in embedded)
            errors.append(err)
        max_error=max(errors)

        Ns.append(N2)
        ells.append(ell2)
        max_meshes.append(max_error)

    assert all(Ns[i+1]>Ns[i] for i in range(len(Ns)-1))
    assert all(ells[i+1]<ells[i] for i in range(len(ells)-1))
    assert all(Ns[i]*ells[i]==L for i in range(len(Ns)))

    return {
        "factors":factors,
        "cycle_sizes":Ns,
        "edge_lengths":[str(x) for x in ells],
        "constant_circumference":str(L),
        "isometry_checks":isometry_checks,
        "max_distance_new_points_to_old_embedded_set":[str(x) for x in max_meshes],
        "final_mesh":str(ells[-1]),
    }


def verify():
    data={name:verify_sequence(factors)
          for name,factors in SEQUENCES.items()}

    # Exact general recurrence identity represented symbolically in text:
    # distance at old level:
    # min(|k-l|,N-|k-l|) * ell
    # fine embedded distance:
    # min(r|k-l|, rN-r|k-l|) * (ell/r)
    # equals old distance for every integer r>=1.
    general_isometry_identity=True

    result={
        "status":"PASS",
        "initial_cycle_size":N0,
        "test_sequences":data,
        "general_refinement_identity":
            "d_(rN)(rk,rl; ell/r) = d_N(k,l; ell)",
        "general_isometry_identity":general_isometry_identity,
        "completion_condition":(
            "for nested homogeneous integer refinements with N_j -> infinity, "
            "mesh L/N_j -> 0 and the metric completion is the circle"
        ),
        "claim":(
            "The operational phase completion to a circle does not depend on "
            "binary/dyadic refinement. Any coherent homogeneous integer "
            "refinement sequence with unbounded resolution and isometric "
            "embedding has the same circle completion."
        ),
        "gtrcm_consequence":(
            "R55-R57's factor-two choice can be removed from the quantum bridge. "
            "The remaining physical requirement is scale-coherent refinement "
            "whose operational mesh can become arbitrarily fine, not a special "
            "binary microscopic subdivision law."
        ),
        "remaining_gap":(
            "Why a cycle regime admits unbounded coherent refinement at all, "
            "and why its operational distance is physically preserved, remain "
            "GEN questions."
        ),
        "not_claimed":[
            "nature has infinitely fine phase resolution",
            "the completion is physically actual rather than representational",
            "U(1) gauge fields or electromagnetism are derived",
            "all physical refinements are homogeneous",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
