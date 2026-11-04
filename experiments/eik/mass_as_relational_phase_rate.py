#!/usr/bin/env python3
r"""Eik R77 — scale-invariant proper-time phase rate as a mass-like label.

Purpose
-------
Test a conditional bridge from the R55–R63 phase hierarchy to relativistic
mass without calling phase "mass" by definition.

Discrete relational regime
--------------------------
At resolution n:
    clock state t_n in C_(2^n)
    phase state phi_n in C_(2^n).

Choose an integer sector label r. Dynamics per local clock tick:
    t -> t+1
    phi -> phi+r
mod 2^n.

Refinement:
    (t,phi) -> (2t,2phi)
from level n to n+1.

One coarse tick is represented by two fine ticks. Exact compatibility:

    embed(U_n(t,phi))
      =
    U_(n+1)^2(embed(t,phi)).

The ratio
    phase steps / clock steps = r
is therefore scale-invariant.

Continuous conditional limit
----------------------------
If the clock and phase completions become continuous and proper-time
translations act continuously on U(1), a one-dimensional phase sector has the
standard character form
    exp(-i omega tau).

Only AFTER a relativistic point-particle/action regime is independently
identified does
    omega = m c^2 / hbar
make r/omega a mass label.

Status: finite group DER / exact DEM / conditional mass bridge / OPEN.
"""

from __future__ import annotations
import json

MIN_N=3
MAX_N=8
RATES=(-5,-2,-1,0,1,3,7)


def mod(n):
    return 1<<n


def U(n,state,r):
    t,phi=state
    N=mod(n)
    return ((t+1)%N,(phi+r)%N)


def iterate(n,state,r,k):
    x=state
    for _ in range(k):
        x=U(n,x,r)
    return x


def embed(state):
    t,phi=state
    return 2*t,2*phi


def verify():
    checks=0
    sector_data=[]

    for r in RATES:
        sector_checks=0
        for n in range(MIN_N,MAX_N):
            N=mod(n)
            for t in range(N):
                for phi in range(N):
                    lhs=embed(U(n,(t,phi),r))
                    rhs=iterate(n+1,embed((t,phi)),r,2)
                    assert lhs==rhs
                    checks+=1
                    sector_checks+=1

        # Relative rate between two sectors is also scale-independent.
        sector_data.append({
            "phase_rate_r":r,
            "refinement_commutation_checks":sector_checks,
        })

    # Compare pairwise relative phase accumulation.
    relative_checks=0
    for n in range(MIN_N,MAX_N):
        N=mod(n)
        for r1 in RATES:
            for r2 in RATES:
                for ticks in (0,1,2,3,5,7):
                    coarse_delta=((r1-r2)*ticks)%N
                    fine_delta=((r1-r2)*(2*ticks))%(2*N)
                    assert fine_delta==(2*coarse_delta)%(2*N)
                    relative_checks+=1

    # Zero-rate sector provides control: no phase accumulation at any scale.
    for n in range(MIN_N,MAX_N+1):
        x=(0,5%mod(n))
        y=iterate(n,x,0,17)
        assert y[1]==x[1]

    # General identity behind the finite audit:
    # embed(t+1,phi+r)=(2t+2,2phi+2r)
    # = U_(n+1)^2(2t,2phi).
    algebraic_refinement_identity=True

    result={
        "status":"PASS",
        "levels":[MIN_N,MAX_N],
        "rates_tested":list(RATES),
        "scale_refinement_checks":checks,
        "general_algebraic_refinement_identity":algebraic_refinement_identity,
        "relative_phase_checks":relative_checks,
        "sectors":sector_data,
        "exact_cross_scale_relation":
            "embed(U_n) = U_(n+1)^2(embed)",
        "claim":(
            "A phase-accumulation rate relative to an internal clock can be an "
            "exact scale-invariant sector label across coherent dyadic "
            "refinements. The label survives changes of resolution without "
            "requiring an absolute external time."
        ),
        "conditional_relativistic_bridge":(
            "If the completed clock variable is proper time tau and continuous "
            "phase translations form exp(-i omega tau), then established "
            "relativistic quantum mechanics identifies omega=m c^2/hbar for a "
            "free massive sector. GTRCM may therefore seek mass as an invariant "
            "relational phase-rate label rather than primitive substance."
        ),
        "not_claimed":[
            "proper time has been generated from P0-P11",
            "continuous phase characters are generated here",
            "mass values or hbar/c are derived",
            "all mass is reducible to one literal internal clock",
            "gravity is derived",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
