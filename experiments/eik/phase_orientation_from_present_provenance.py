#!/usr/bin/env python3
"""Eik R92 — relational phase orientation from present provenance, not a d-bit.

Upstream conditional input
--------------------------
Assume an anonymous cycle C_N has been generated/selected as a relational
regime (R90 gives one conditional route via event/participant duality).

Do NOT add an independent orientation bit.

State
-----
(r, q, p)
where:
- r is a reference locus;
- q,p are adjacent cycle loci;
- q -> p is the PRESENT retained one-step continuation/provenance of a moving
  individuation.

The ordered adjacent pair itself determines local traversal direction.

Microstep
---------
Continue through p to its other neighbour p2:
    (r,q,p) -> (r,p,p2).

This is reversible: from (r,q,p), the previous q0 is the other neighbour of q
besides p.

Gauge
-----
Temporary cycle labels are coordinates. Quotient by the full dihedral D_N,
acting on r,q,p alike. Reflection automatically reverses the ordered edge;
there is no separately transformed orientation variable.

Gauge-invariant relational phase
--------------------------------
In temporary coordinates derive
    d(q,p) = +1 if p=q+1 mod N, else -1
and
    phi = d(q,p) * (p-r) mod N.

Under the microstep:
    phi' = phi + 1 mod N.

Thus the quotient is C_N exactly, as in R63, but orientation is encoded by
present historical relation q->p rather than an extra primitive d-bit.

Status: finite group/action DER / exhaustive DEM / conditional GTRCM bridge.
"""

from __future__ import annotations
import json

MIN_N=4
MAX_N=64


def states(N):
    out=[]
    for r in range(N):
        for q in range(N):
            for p in ((q-1)%N,(q+1)%N):
                out.append((r,q,p))
    return tuple(out)


def direction(N,q,p):
    if p==(q+1)%N:
        return 1
    if p==(q-1)%N:
        return -1
    raise ValueError("q,p not adjacent")


def other_neighbor(N,center,known_neighbor):
    a=(center-1)%N
    b=(center+1)%N
    if known_neighbor==a:
        return b
    if known_neighbor==b:
        return a
    raise ValueError("not adjacent")


def step(N,s):
    r,q,p=s
    p2=other_neighbor(N,p,q)
    return (r,p,p2)


def inv(N,s):
    r,q,p=s
    q0=other_neighbor(N,q,p)
    return (r,q0,q)


def rotate(N,s,k):
    r,q,p=s
    return ((r+k)%N,(q+k)%N,(p+k)%N)


def reflect(N,s,k):
    r,q,p=s
    return ((k-r)%N,(k-q)%N,(k-p)%N)


def phase(N,s):
    r,q,p=s
    d=direction(N,q,p)
    return (d*(p-r))%N


def orbit(N,s):
    imgs=set()
    for k in range(N):
        imgs.add(rotate(N,s,k))
        imgs.add(reflect(N,s,k))
    return frozenset(imgs)


def verify():
    levels=[]
    eq_checks=0
    phase_checks=0

    N=MIN_N
    while N<=MAX_N:
        S=states(N)
        assert len(S)==2*N*N
        assert len(set(S))==len(S)

        # Exact reversibility.
        assert len({step(N,s) for s in S})==len(S)
        assert all(inv(N,step(N,s))==s for s in S)
        assert all(step(N,inv(N,s))==s for s in S)

        # Full D_N equivariance, with no extra orientation variable.
        for s in S:
            for k in range(N):
                assert step(N,rotate(N,s,k))==rotate(N,step(N,s),k)
                assert step(N,reflect(N,s,k))==reflect(N,step(N,s),k)
                eq_checks+=2

            ph=phase(N,s)
            assert phase(N,step(N,s))==(ph+1)%N
            phase_checks+=1

        # Gauge orbits exactly equal phase classes.
        seen=set()
        phase_to_orbit={}
        for s in S:
            if s in seen:
                continue
            O=orbit(N,s)
            seen.update(O)
            vals={phase(N,x) for x in O}
            assert len(vals)==1
            ph=next(iter(vals))
            assert ph not in phase_to_orbit
            phase_to_orbit[ph]=O

        assert len(phase_to_orbit)==N
        assert set(phase_to_orbit)==set(range(N))
        assert all(len(O)==2*N for O in phase_to_orbit.values())

        # Direction is derived from q,p; it is not an independent state bit.
        direction_counts={
            1:sum(1 for _,q,p in S if direction(N,q,p)==1),
            -1:sum(1 for _,q,p in S if direction(N,q,p)==-1),
        }
        assert direction_counts[1]==direction_counts[-1]==N*N

        levels.append({
            "N":N,
            "labelled_states":len(S),
            "gauge_orbits":len(phase_to_orbit),
            "states_per_orbit":2*N,
            "derived_direction_counts":direction_counts,
            "quotient_dynamics":"phi -> phi+1 mod N",
        })
        N*=2

    result={
        "status":"PASS",
        "ring_sizes":[x["N"] for x in levels],
        "dihedral_equivariance_checks":eq_checks,
        "phase_update_checks":phase_checks,
        "independent_orientation_bits_stored":0,
        "orientation_source":"present ordered provenance edge q -> p",
        "levels":levels,
        "claim":(
            "An oriented cyclic phase does not require an independent orientation "
            "bit. A retained present continuation relation (previous locus -> "
            "current locus) supplies orientation, and the dihedral gauge quotient "
            "is exactly the same C_N phase cycle."
        ),
        "gtrcm_consequence":(
            "Conditional on a cyclic relational regime, P7-style present history "
            "can supply the orientation needed for relational phase. Time/phase "
            "orientation can be carried by current provenance rather than an "
            "external master direction."
        ),
        "remaining_gap":(
            "The cycle regime, reference individuation and persistence of one "
            "continuation edge still require physical generation. This does not "
            "derive U(1), Hilbert space, Born, or actual JA by itself."
        ),
        "not_claimed":[
            "past time exists as q",
            "q and p are fundamental particles",
            "physical time is phase",
            "every history produces a cyclic phase sector",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result

if __name__=="__main__":
    verify()
