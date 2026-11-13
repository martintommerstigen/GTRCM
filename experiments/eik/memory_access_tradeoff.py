#!/usr/bin/env python3
"""Eik R21 — exact memory/access tradeoff on one fixed micro process.

Micro process:
the same deterministic 8-state configuration cycle as R19/R20.

Four observation regimes:
  Q0: A = e01&e12&e23
  Q1: (A,e01)
  Q2: (A,e01,e12)
  Q3: full (e01,e12,e23)

For each regime, find the shortest retained observation-history needed to
distinguish all 8 predictive phases exactly.

Result:
  Q0 -> 7 history symbols
  Q1 -> 4
  Q2 -> 2
  Q3 -> 1

Thus direct access and retained history are partially substitutable resources
for predictive closure in this representation.

Status: REP / exact DER / DEM. Not a universal information-cost law.
"""

from __future__ import annotations
import json

CYCLE=(
    (0,0,0),
    (0,0,1),
    (0,1,1),
    (0,1,0),
    (1,1,0),
    (1,1,1),
    (1,0,1),
    (1,0,0),
)
N=len(CYCLE)

def active(c):
    return c[0]&c[1]&c[2]

OBS={
    "A_only": lambda c:(active(c),),
    "A_plus_e01": lambda c:(active(c),c[0]),
    "A_plus_e01_e12": lambda c:(active(c),c[0],c[1]),
    "full_config": lambda c:c,
}

def signature(obs,phase,length):
    return tuple(
        obs(CYCLE[(phase-i)%N])
        for i in range(length-1,-1,-1)
    )

def min_history(obs):
    for L in range(1,N+1):
        sigs=[signature(obs,p,L) for p in range(N)]
        if len(set(sigs))==N:
            return L,sigs
    return None,None

def verify():
    results={}
    expected={
        "A_only":7,
        "A_plus_e01":4,
        "A_plus_e01_e12":2,
        "full_config":1,
    }
    for name,obs in OBS.items():
        L,sigs=min_history(obs)
        assert L==expected[name]
        results[name]={
            "direct_observation_components":len(obs(CYCLE[0])),
            "minimum_history_length_for_exact_phase":L,
            "distinct_current_observations":len({obs(c) for c in CYCLE}),
        }

    # Strict monotone reduction in this chosen access ladder.
    frontier=[results[k]["minimum_history_length_for_exact_phase"] for k in OBS]
    assert frontier==[7,4,2,1]

    result={
        "status":"PASS",
        "predictive_phases":8,
        "tradeoff":results,
        "history_lengths_frontier":frontier,
        "claim":(
            "On this fixed process, richer direct physical access reduces the "
            "amount of retained observation history required for exact "
            "prediction. Conversely, sufficient retained history can compensate "
            "for a coarse instantaneous sensor."
        ),
        "not_claimed":[
            "memory and sensing are universally interchangeable",
            "these component counts are physical energy costs",
            "persistent memory is required for event-local individuation",
            "the optimal architecture is universal",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result

if __name__=="__main__":
    verify()
