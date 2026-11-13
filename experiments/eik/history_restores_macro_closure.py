#!/usr/bin/env python3
"""Eik R20 — history can restore predictive closure without micro access.

Micro dynamics is the fixed 8-state Gray cycle used in R19.
Macro observation is A=e01&e12&e23, producing the periodic binary word

    0 0 0 0 0 1 0 0

and repeating.

Current macro observation alone has only two values and is not Markov-closed:
different hidden phases with A=0 have different futures.

But the retained macro history determines phase once enough context includes
the last distinguishing pattern. For this deterministic primitive period-8
process, the eight cyclic future sequences are distinct; the minimal exact
predictive phase representation therefore has 8 states even though the current
observation alphabet has only 2 symbols.

This is a finite deterministic analogue of causal-state reconstruction.
Status: REP / exact DER / DEM. Known predictive-state/computational-mechanics
mathematics; not a new theorem and not ontology.
"""

from __future__ import annotations
import json

WORD=(0,0,0,0,0,1,0,0)
N=len(WORD)


def future(phase:int, horizon:int=32)->tuple[int,...]:
    return tuple(WORD[(phase+i)%N] for i in range(horizon))


def suffix_history(phase:int, length:int)->tuple[int,...]:
    # History ending at current phase, inclusive.
    return tuple(WORD[(phase-i)%N] for i in range(length-1,-1,-1))


def verify():
    # Primitive period is exactly 8.
    assert all(
        any(WORD[i] != WORD[(i+p)%N] for i in range(N))
        for p in range(1,N)
    )

    futures={phase:future(phase,32) for phase in range(N)}
    assert len(set(futures.values()))==N

    current_classes={}
    for phase,x in enumerate(WORD):
        current_classes.setdefault(x,[]).append(phase)
    assert len(current_classes)==2
    assert len(current_classes[0])==7
    assert len(current_classes[1])==1

    # Current macro=0 is not sufficient: its phases have different futures.
    zero_futures={futures[p] for p in current_classes[0]}
    assert len(zero_futures)==7

    # Find shortest retained macro-history length that distinguishes all phases.
    min_len=None
    signatures=None
    for L in range(1,N+1):
        sig={p:suffix_history(p,L) for p in range(N)}
        if len(set(sig.values()))==N:
            min_len=L
            signatures=sig
            break

    assert min_len is not None
    assert signatures is not None

    # Given predictive phase, next macro symbol is deterministic.
    next_symbol={p:WORD[(p+1)%N] for p in range(N)}

    result={
        "status":"PASS",
        "periodic_macro_word":"".join(map(str,WORD)),
        "current_observation_classes":{
            str(k):v for k,v in current_classes.items()
        },
        "distinct_predictive_futures_from_macro0":len(zero_futures),
        "exact_predictive_phase_states":len(set(futures.values())),
        "shortest_macro_history_length_distinguishing_all_phases":min_len,
        "history_signatures":{
            str(p):"".join(map(str,signatures[p])) for p in range(N)
        },
        "next_symbol_by_predictive_phase":next_symbol,
        "claim":(
            "A macro process that is not closed under its instantaneous "
            "observation can regain exact predictive closure by retaining "
            "sufficient history. The history does not recreate the hidden "
            "micro-objects as ontology; it supplies the distinctions needed "
            "for future response."
        ),
        "not_claimed":[
            "all hidden microstates are recoverable from history",
            "memory is required for event-local individuation",
            "causal-state mathematics is new",
            "fundamental time is a stored symbol sequence",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
