#!/usr/bin/env python3
"""Eik R101 — phase refinement from dynamical orbits, not a spatial/contact ring.

Correction of a representational conflation.

Two distinct uses of cycle graphs exist in the current GTRCM work:

1. INCIDENCE cycle (R90):
   vertices = participant-loci, edges = dyadic contact events.
   This is a relational/contact structure and is conditional on dyadic incidence.

2. DYNAMICAL orbit cycle (R99/R100):
   vertices = relational configurations, directed edge = one actual update.
   This is a state-transition structure.

Graph isomorphism between two C_N representations does NOT identify their
physical meaning.

Question
--------
Does the R93 circle/U(1)-type completion require an incidence ring?

No.  Start only with a cyclic dynamical orbit:
    X_N = Z/NZ
    F_N(q) = q+1 mod N.

For any homogeneous integer refinement r:
    N' = rN
    embed(q) = r q
and one coarse update is represented by r fine updates:
    embed(F_N(q)) = F_(rN)^r(embed(q)).

Define operational distance purely by minimum update/inverse-update depth,
normalized by one full recurrence:
    d_N(q1,q2) = min(|q1-q2|, N-|q1-q2|)/N.

The embedding is exactly isometric.  If resolution grows without bound, the
metric completion is the circle R/Z.

No separate spatial ring, marker positions, or contact-incidence cycle is
needed for this mathematical bridge.

Status: cyclic dynamical systems / exact DER / DEM / representational correction.
"""

from __future__ import annotations
from fractions import Fraction as F
import json

REFINEMENTS = {
    "2x": [2,2,2,2,2],
    "3x": [3,3,3,3],
    "mixed": [2,3,5,2],
}

N0=4


def step(N,q,k=1):
    return (q+k)%N


def embed(q,r):
    return r*q


def d(N,a,b):
    delta=abs(a-b)%N
    return F(min(delta,N-delta),N)


def verify_chain(factors):
    N=N0
    levels=[N]
    commutation_checks=0
    isometry_checks=0

    for r in factors:
        N2=r*N

        for q in range(N):
            lhs=embed(step(N,q),r)
            rhs=step(N2,embed(q,r),r)
            assert lhs==rhs
            commutation_checks+=1

        for a in range(N):
            for b in range(N):
                assert d(N2,embed(a,r),embed(b,r))==d(N,a,b)
                isometry_checks+=1

        N=N2
        levels.append(N)

    meshes=[str(F(1,n)) for n in levels]
    assert all(F(meshes[i+1]) < F(meshes[i])
               for i in range(len(meshes)-1))

    return {
        "refinement_factors":factors,
        "orbit_sizes":levels,
        "normalized_update_meshes":meshes,
        "coarse_fine_dynamics_commutation_checks":commutation_checks,
        "isometry_checks":isometry_checks,
    }


def verify():
    data={name:verify_chain(factors)
          for name,factors in REFINEMENTS.items()}

    result={
        "status":"PASS",
        "initial_orbit":"R99/R100 C4-like relational-state cycle",
        "chains":data,
        "general_identity":"embed(F_N(q)) = F_(rN)^r(embed(q))",
        "metric":"minimum update/inverse-update depth divided by recurrence N",
        "completion_if_N_tends_to_infinity":"R/Z (circle)",
        "claim":(
            "The cyclic phase-completion bridge can be formulated entirely in "
            "terms of refinement of relational STATE-TRANSITION orbits. It does "
            "not require the physical contact/incidence structure itself to be "
            "a ring."
        ),
        "negative_result":(
            "An incidence cycle C_N and a state-transition cycle C_N must not be "
            "identified merely because they are graph-isomorphic. R90/R95 concern "
            "relational incidence sectors; R99-R101 concern dynamical response "
            "orbits."
        ),
        "gtrcm_consequence":(
            "The event-first complex/phase route survives higher-arity incidence "
            "sectors such as Fano. A local dynamical orbit may carry phase-like "
            "structure regardless of whether the larger contact closure is dyadic."
        ),
        "remaining_gap":(
            "GTRCM still must generate why the R99 C4 orbit admits physically "
            "coherent arbitrarily fine orbit refinements and why the resulting "
            "completion is operationally real rather than a mathematical ideal."
        ),
        "not_claimed":[
            "physical space is R/Z",
            "time is a phase circle",
            "all dynamical orbits refine indefinitely",
            "U(1) gauge fields or quantum amplitudes are derived",
        ],
    }

    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
