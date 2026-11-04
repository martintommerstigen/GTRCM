#!/usr/bin/env python3
r"""Eik R61 — no finite horizon proves fundamental stochastic actualization.

Deterministic reversible fine model
-----------------------------------
Choose a tape length N. Fine state:
    (tape, pointer)
where tape is an N-bit string and pointer p in Z_N.

Dynamics:
    pointer p -> p+1 mod N
    tape unchanged.

Observable/actual output at each step:
    y_t = tape[p_t].

The fine dynamics is a bijection. If the unknown initial tape is uniformly
distributed over all 2^N strings and p=0, then for every horizon h <= N the
output transcript y_0...y_(h-1) is EXACTLY uniform over all 2^h bit strings:
it is statistically identical to h independent fair stochastic actualizations.

At h=N+1 the deterministic cyclic model is exposed:
    y_N = y_0
always,
where genuine i.i.d. fair bits would satisfy this only with probability 1/2.

Therefore for ANY finite tested horizon H one can choose N>H and construct a
reversible deterministic fine model that matches the full H-step stochastic
transcript distribution exactly.

This is not a hidden-variable theory of quantum mechanics. It is a finite
identifiability no-go about stochastic vs deterministic actualization.

Status: elementary probability/dynamical DER / exhaustive DEM / NEG.
"""

from __future__ import annotations
from itertools import product
from collections import Counter
from fractions import Fraction as F
import json

MAX_N=10


def step(state,N):
    tape,p=state
    return tape,(p+1)%N


def observe(state):
    tape,p=state
    return tape[p]


def transcript(tape,N,h):
    state=(tape,0)
    out=[]
    for _ in range(h):
        out.append(observe(state))
        state=step(state,N)
    return tuple(out)


def distribution(N,h):
    counts=Counter()
    tapes=tuple(product((0,1),repeat=N))
    for tape in tapes:
        counts[transcript(tape,N,h)]+=1
    total=len(tapes)
    return {k:F(v,total) for k,v in counts.items()}


def iid_fair_distribution(h):
    p=F(1,1<<h)
    return {bits:p for bits in product((0,1),repeat=h)}


def verify():
    audits=[]
    bijection_checks=0

    for N in range(1,MAX_N+1):
        states=[
            (tape,p)
            for tape in product((0,1),repeat=N)
            for p in range(N)
        ]
        images={step(s,N) for s in states}
        assert len(images)==len(states)
        bijection_checks+=len(states)

        # Exact i.i.d. agreement through full tape length.
        for h in range(1,N+1):
            assert distribution(N,h)==iid_fair_distribution(h)

        # At N+1 recurrence is detectable.
        d=distribution(N,N+1)
        iid=iid_fair_distribution(N+1)
        assert d!=iid
        repeat_prob=sum(
            p for bits,p in d.items()
            if bits[-1]==bits[0]
        )
        iid_repeat_prob=sum(
            p for bits,p in iid.items()
            if bits[-1]==bits[0]
        )
        assert repeat_prob==1
        assert iid_repeat_prob==F(1,2)

        audits.append({
            "tape_length":N,
            "exact_iid_horizons":f"1..{N}",
            "first_exposing_horizon":N+1,
            "deterministic_repeat_probability_yN_equals_y0":"1",
            "iid_repeat_probability":"1/2",
        })

    # Explicit arbitrary finite-horizon statement for H=1..9:
    witnesses=[]
    for H in range(1,MAX_N):
        N=H+1
        assert distribution(N,H)==iid_fair_distribution(H)
        witnesses.append({
            "tested_horizon_H":H,
            "deterministic_tape_length_used":N,
            "full_H_step_distribution_identical_to_iid":True,
        })

    result={
        "status":"PASS",
        "max_tape_length_checked":MAX_N,
        "fine_bijection_state_checks":bijection_checks,
        "audits":audits,
        "finite_horizon_witnesses":witnesses,
        "claim":(
            "No finite transcript horizon can by itself establish that observed "
            "random actualization is fundamental. A reversible deterministic "
            "fine process with sufficiently long hidden present structure can "
            "match the complete i.i.d. transcript distribution exactly through "
            "that horizon and diverge only later."
        ),
        "gtrcm_consequence":(
            "The P9 JA-gap cannot be closed by declaring observed randomness "
            "fundamental from finite data, nor by declaring a hidden selector "
            "without evidence. Deterministic finer closure and genuinely "
            "stochastic actualization remain distinct compatible continuations "
            "until a physical probe/history separates them."
        ),
        "not_claimed":[
            "quantum randomness is deterministic",
            "Bell/contextuality are evaded",
            "an infinite deterministic tape exists in nature",
            "all stochastic laws admit local reversible finite dilations forever",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
