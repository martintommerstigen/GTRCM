#!/usr/bin/env python3
r"""Eik R63 — relational phase from an anonymous oriented ring.

Motivation
----------
R55–R57 assumed a phase cycle C_N. Here we ask whether that cycle can itself be
obtained as a gauge-invariant relational degree of freedom.

Physical representation at resolution N
---------------------------------------
An anonymous ring C_N with:
- reference marker r in Z_N;
- moving marker p in Z_N;
- orientation d in {+1,-1}.

Temporary vertex numbers are coordinates only.

Microstep:
    p' = p + d mod N
    r' = r
    d' = d

Gauge group: the full dihedral group D_N.
Rotations:
    (r,p,d) -> (r+k,p+k,d)
Reflections:
    (r,p,d) -> (k-r,k-p,-d).

The orientation flips under reflection because clockwise/counterclockwise swap.

Gauge-invariant relational phase:
    phi = d * (p-r) mod N.

Under the microstep:
    phi' = phi + 1 mod N.

Thus the quotient by D_N is exactly one N-cycle C_N: phase is not absolute
position but oriented relative displacement between two physical markers.

Refinement
----------
Subdivide every ring edge into two:
    N -> 2N
    (r,p,d) -> (2r,2p,d).

Old relational phase phi embeds as 2 phi.
One coarse microstep corresponds to TWO fine microsteps:

    embed(step_N(s)) = step_(2N)^2(embed(s)).

So the C4 -> C8 -> ... hierarchy of R55 can be represented by anonymous local
ring refinement without absolute vertex names.

Remaining assumptions
---------------------
The ring topology, two markers, orientation degree and edge-subdivision rule are
still REP. R63 does not derive electromagnetism, U(1) gauge fields or Born.

Status: finite group/action DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations
import json

MIN_N=4
MAX_N=64


def states(N):
    return tuple((r,p,d) for r in range(N) for p in range(N) for d in (-1,1))


def step(N,s):
    r,p,d=s
    return (r,(p+d)%N,d)


def step_k(N,s,k):
    x=s
    for _ in range(k):
        x=step(N,x)
    return x


def rotate(N,s,k):
    r,p,d=s
    return ((r+k)%N,(p+k)%N,d)


def reflect(N,s,k):
    r,p,d=s
    return ((k-r)%N,(k-p)%N,-d)


def phase(N,s):
    r,p,d=s
    return (d*(p-r))%N


def embed(s):
    r,p,d=s
    return (2*r,2*p,d)


def canonical_orbit_signature(N,s):
    # phase should be a complete invariant; return all gauge images to verify.
    imgs=set()
    for k in range(N):
        imgs.add(rotate(N,s,k))
        imgs.add(reflect(N,s,k))
    return frozenset(imgs)


def verify():
    Ns=[]
    N=MIN_N
    while N<=MAX_N:
        Ns.append(N)
        N*=2

    level_data=[]
    equivariance_checks=0
    phase_checks=0
    refinement_checks=0

    for N in Ns:
        S=states(N)
        assert len(S)==2*N*N

        # Full D_N equivariance.
        for s in S:
            for k in range(N):
                assert step(N,rotate(N,s,k)) == rotate(N,step(N,s),k)
                assert step(N,reflect(N,s,k)) == reflect(N,step(N,s),k)
                equivariance_checks+=2

            ph=phase(N,s)
            assert phase(N,step(N,s))==(ph+1)%N
            phase_checks+=1

        # Gauge orbits are exactly phase classes.
        phase_to_orbit={}
        seen=set()
        for s in S:
            if s in seen:
                continue
            orb=canonical_orbit_signature(N,s)
            seen.update(orb)
            vals={phase(N,x) for x in orb}
            assert len(vals)==1
            ph=next(iter(vals))
            assert ph not in phase_to_orbit
            phase_to_orbit[ph]=orb

        assert len(seen)==len(S)
        assert len(phase_to_orbit)==N
        assert set(phase_to_orbit)==set(range(N))
        assert all(len(orb)==2*N for orb in phase_to_orbit.values())

        level_data.append({
            "N":N,
            "labelled_states":len(S),
            "gauge_group_size":2*N,
            "gauge_orbits":len(phase_to_orbit),
            "states_per_orbit":2*N,
            "quotient_dynamics":"phi -> phi+1 mod N",
        })

    # Exact refinement compatibility between adjacent dyadic levels.
    for N in Ns[:-1]:
        for s in states(N):
            fine=embed(s)
            assert phase(2*N,fine)==(2*phase(N,s))%(2*N)
            lhs=embed(step(N,s))
            rhs=step_k(2*N,fine,2)
            assert lhs==rhs
            refinement_checks+=1

    result={
        "status":"PASS",
        "ring_sizes":Ns,
        "dihedral_equivariance_checks":equivariance_checks,
        "phase_update_checks":phase_checks,
        "refinement_state_checks":refinement_checks,
        "all_vertex_labels_gauge_under_DN":True,
        "gauge_quotient_is_relative_phase_cycle":True,
        "coarse_step_equals_two_fine_steps":True,
        "levels":level_data,
        "claim":(
            "A cyclic phase degree can arise as the complete gauge-invariant "
            "relative displacement of two physical markers on an anonymous "
            "oriented ring. Absolute vertex position disappears under D_N, while "
            "the quotient dynamics is exactly C_N. Dyadic edge subdivision "
            "reproduces the coherent phase refinement used in R55-R57."
        ),
        "gtrcm_consequence":(
            "The phase-cycle assumption can be weakened: it need not be an "
            "absolute internal angle, only a relational holonomy-like coordinate "
            "between physically individuated markers in an oriented closed "
            "contact structure. Remaining GEN is why such closed oriented "
            "structures, markers and refinements arise."
        ),
        "not_claimed":[
            "physical space is a ring",
            "markers are fundamental particles",
            "orientation is fundamental time",
            "U(1) gauge connection or electromagnetism is derived",
            "ring refinement is nature's scale law",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
