#!/usr/bin/env python3
"""Eik R31 — local contact token replaces an external round scheduler.

R30 used a six-valued selector sigma for the six edge-order permutations.
R31 factorizes that selector into a physically interpretable moving token:

    p in {0,1,2}   current active edge
    d in {-1,+1}   orientation/direction around the three-edge contact cycle

One microscopic step:
    1. apply the local half-exchange event on edge p
    2. move token p <- p+d (mod 3)
    3. keep d

Over three steps, the six (p,d) initial token states generate exactly the six
permutations of the three edge contacts.

The full update on (world,p,d) is bijective. No external per-round scheduler
is needed after the token state and update law are specified.

Important: p,d and the token-motion rule are still assumed physical structure.
This internalizes scheduling; it does not generate contact orientation from P0.

Status: REP / exact DER / exhaustive DEM.
"""

from __future__ import annotations

from itertools import product, permutations
import json

World=tuple[int,int,int,int,int,int,int]
Token=tuple[int,int]  # p, d encoded as +/-1
Ext=tuple[World,int,int]

WORLDS=tuple(product((0,1),repeat=7))
TOKENS=tuple((p,d) for p in range(3) for d in (-1,1))


def local_f(a:int,b:int,m:int):
    if a==b:
        return a,b,m
    if m==0:
        return a,b,1
    return b,a,0


def edge(s:World,e:int)->World:
    nodes=list(s[:4]); meds=list(s[4:])
    a,b,m=local_f(nodes[e],nodes[e+1],meds[e])
    nodes[e],nodes[e+1],meds[e]=a,b,m
    return tuple(nodes+meds)  # type: ignore[return-value]


def microstep(ext:Ext)->Ext:
    world,p,d=ext
    world2=edge(world,p)
    p2=(p+d)%3
    return world2,p2,d


def inverse_microstep(ext:Ext)->Ext:
    world2,p2,d=ext
    p=(p2-d)%3
    # local half-exchange is NOT itself an involution. Need its inverse.
    # Derive inverse by exhaustive lookup on the 3-bit local state.
    target_edge=p
    candidates=[]
    for a,b,m in product((0,1),repeat=3):
        trial_nodes=list(world2[:4])
        trial_meds=list(world2[4:])
        trial_nodes[target_edge]=a
        trial_nodes[target_edge+1]=b
        trial_meds[target_edge]=m
        trial=tuple(trial_nodes+trial_meds)
        if edge(trial,target_edge)==world2:
            candidates.append(trial)
    assert len(candidates)==1
    return candidates[0],p,d


def three_step_order(token:Token)->tuple[int,int,int]:
    p,d=token
    out=[]
    for _ in range(3):
        out.append(p)
        p=(p+d)%3
    return tuple(out)  # type: ignore[return-value]


def three_steps(ext:Ext)->Ext:
    x=ext
    for _ in range(3):
        x=microstep(x)
    return x


def verify():
    orders={token:three_step_order(token) for token in TOKENS}
    assert set(orders.values())==set(permutations(range(3)))

    ext_states=[(w,p,d) for w in WORLDS for p,d in TOKENS]
    assert len(ext_states)==768

    # Full microscopic step is bijective.
    assert len({microstep(x) for x in ext_states})==len(ext_states)
    assert all(inverse_microstep(microstep(x))==x for x in ext_states)
    assert all(microstep(inverse_microstep(x))==x for x in ext_states)

    # Three steps return token position to itself and enact one of six schedules.
    for w in WORLDS:
        for token in TOKENS:
            p,d=token
            out,p2,d2=three_steps((w,p,d))
            assert p2==p and d2==d
            expected=w
            for e in orders[token]:
                expected=edge(expected,e)
            assert out==expected

    # Forgetting token reintroduces underdetermination for exactly the familiar
    # visible worlds from R28/R30.
    open_worlds=0
    max_out=1
    for w in WORLDS:
        outs={three_steps((w,p,d))[0] for p,d in TOKENS}
        if len(outs)>1:
            open_worlds+=1
            max_out=max(max_out,len(outs))
    assert open_worlds==74
    assert max_out==4

    result={
        "status":"PASS",
        "world_states":len(WORLDS),
        "token_states":len(TOKENS),
        "extended_states":len(ext_states),
        "token_to_three_step_order":{
            f"p{p}_d{d:+d}":"".join(map(str,o))
            for (p,d),o in orders.items()
        },
        "all_six_orders_generated":True,
        "microstep_bijective":True,
        "worlds_open_when_token_forgotten":open_worlds,
        "max_next_worlds_when_token_forgotten":max_out,
        "claim":(
            "An external schedule over local contacts can be represented as a "
            "moving physical orientation/location token. Once included in the "
            "world state, the local evolution is closed and reversible; when "
            "the token is omitted, the coarse world becomes open again."
        ),
        "not_claimed":[
            "the token is fundamental time",
            "three edges are physically privileged",
            "the token state is generated from GTRCM ontology",
            "this derives relativistic local causality",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
