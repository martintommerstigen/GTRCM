#!/usr/bin/env python3
"""Eik R28 — lower bound on missing event-selection information.

Use the R24 four-node chain with three overlapping local half-exchange events.
One "round" applies each edge exactly once, but the six admissible orders are
not selected by the local law.

For each fine initial state x and operational projection q, define

    O_q(x) = { q(F_pi(x)) : pi is one of the 3! edge orders }.

If |O_q(x)| = m > 1, the current state + local event rule + event multiset
does not determine one exact next q-state.

Any deterministic completion that selects one of those m operationally
distinct outcomes must contain at least

    ceil(log2 m)

bits of selector information for that case (or equivalent non-binary state).
A stochastic completion instead requires an additional probability law.

Exact enumeration over 2^7=128 full states.

Status: elementary information-theoretic DER / exhaustive DEM / NEG in the
chosen finite representation. Not a claim that nature stores literal bits.
"""

from __future__ import annotations

from itertools import product, permutations
from math import ceil, log2
from collections import Counter
import json

State=tuple[int,int,int,int,int,int,int]
STATES=tuple(product((0,1),repeat=7))
ORDERS=tuple(permutations(range(3)))


def local_f(a:int,b:int,m:int):
    if a==b:
        return a,b,m
    if m==0:
        return a,b,1
    return b,a,0


def edge(s:State,e:int)->State:
    nodes=list(s[:4]); meds=list(s[4:])
    a,b,m=local_f(nodes[e],nodes[e+1],meds[e])
    nodes[e],nodes[e+1],meds[e]=a,b,m
    return tuple(nodes+meds)  # type: ignore[return-value]


def round_out(s:State,order:tuple[int,int,int])->State:
    x=s
    for e in order:
        x=edge(x,e)
    return x


PROJECTIONS={
    "full_state":lambda s:s,
    "participants":lambda s:s[:4],
    "right_sensor":lambda s:(s[3],),
    "participant_count":lambda s:(sum(s[:4]),),
}


def audit(q):
    cardinalities=[]
    witnesses=[]
    for s in STATES:
        outcomes={q(round_out(s,o)) for o in ORDERS}
        m=len(outcomes)
        cardinalities.append(m)
        if m>1:
            witnesses.append({
                "initial":"".join(map(str,s)),
                "distinct_outcomes":m,
                "selector_bits_lower_bound":ceil(log2(m)),
                "outcomes":[list(x) for x in sorted(outcomes)],
            })

    hist=Counter(cardinalities)
    max_m=max(cardinalities)
    bits=0 if max_m==1 else ceil(log2(max_m))
    return {
        "outcome_cardinality_histogram":dict(sorted(hist.items())),
        "max_distinct_next_outcomes":max_m,
        "max_selector_bits_lower_bound":bits,
        "states_with_underdetermined_next":sum(1 for m in cardinalities if m>1),
        "sample_witnesses":witnesses[:5],
    }


def verify():
    audits={name:audit(q) for name,q in PROJECTIONS.items()}

    assert audits["full_state"]["outcome_cardinality_histogram"] == {
        1:54, 2:28, 3:28, 4:18
    }
    assert audits["full_state"]["max_distinct_next_outcomes"]==4
    assert audits["full_state"]["max_selector_bits_lower_bound"]==2

    assert audits["participant_count"]["max_distinct_next_outcomes"]==1
    assert audits["participant_count"]["max_selector_bits_lower_bound"]==0
    assert audits["participant_count"]["states_with_underdetermined_next"]==0

    # Sensor projection is binary, so at most one selector bit is needed
    # operationally even though fine continuation may require two.
    assert audits["right_sensor"]["max_distinct_next_outcomes"]<=2
    assert audits["right_sensor"]["max_selector_bits_lower_bound"]<=1

    result={
        "status":"PASS",
        "fine_states_checked":len(STATES),
        "admissible_orders_per_round":len(ORDERS),
        "audits":audits,
        "claim":(
            "A local event law plus an unordered set of admissible contacts can "
            "leave the next state underdetermined. The minimum additional "
            "selection information is scale-relative because distinct fine "
            "outcomes may collapse under a coarser operational projection."
        ),
        "conditional_bound":(
            "For exact deterministic continuation at scale S, if m distinct "
            "S-accessible next outcomes remain possible from the same represented "
            "current state and local-law data, at least ceil(log2 m) bits of "
            "equivalent selector state are required to choose one. A stochastic "
            "completion requires an additional distribution instead."
        ),
        "not_claimed":[
            "nature uses literal binary selector bits",
            "the selector is external to a future complete theory",
            "probability is fundamental rather than epistemic",
            "participant_count is the correct macroscopic scale",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
