#!/usr/bin/env python3
"""Eik R30 — physicalizing the event selector restores closure.

R28/R29 left an external schedule/measure outside the local half-exchange law.

Here the schedule selector sigma is made part of the represented current
physical state.

Extended state:
    (world, sigma)
where world is the 7-bit four-node/three-mediator state and
sigma in {0,...,5} selects one of the six edge-order permutations.

One deterministic update:
    U(world,sigma) = (F_sigma(world), sigma_next)

with sigma_next=(sigma+1) mod 6 for this test.

The extended dynamics is deterministic and closed.
Projection that forgets sigma reproduces the earlier ambiguity: identical
visible world states with different hidden sigma can have different next worlds.

Thus an "external scheduler" can be internalized as physical state, but this
does not derive the selector state or its update law. It relocates the GEN gap.

Status: REP / exact DER / DEM / NEG.
"""

from __future__ import annotations

from itertools import product, permutations
import json

World=tuple[int,int,int,int,int,int,int]
Extended=tuple[World,int]
WORLDS=tuple(product((0,1),repeat=7))
ORDERS=tuple(permutations(range(3)))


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


def apply_schedule(world:World,sigma:int)->World:
    x=world
    for e in ORDERS[sigma]:
        x=edge(x,e)
    return x


def U(ext:Extended)->Extended:
    world,sigma=ext
    return apply_schedule(world,sigma),(sigma+1)%len(ORDERS)


def visible(ext:Extended)->World:
    return ext[0]


def closure_violations_forget_selector():
    # We don't need pairwise 768^2 enumeration: compare the six next visible
    # outcomes for every one current visible world.
    violations=[]
    for world in WORLDS:
        outs={visible(U((world,sigma))) for sigma in range(6)}
        if len(outs)>1:
            violations.append({
                "world":"".join(map(str,world)),
                "distinct_next_visible":len(outs),
            })
    return violations


def verify():
    ext_states=[(w,s) for w in WORLDS for s in range(6)]
    assert len(ext_states)==768

    # U is a total deterministic map.
    assert all(U(x) in set(ext_states) for x in ext_states)

    # Each schedule map is bijective because each local map is bijective.
    for sigma in range(6):
        assert len({apply_schedule(w,sigma) for w in WORLDS})==len(WORLDS)

    # Since sigma cycles bijectively and each schedule map is bijective,
    # the full extended update is bijective.
    assert len({U(x) for x in ext_states})==len(ext_states)

    violations=closure_violations_forget_selector()
    assert len(violations)==74
    assert max(v["distinct_next_visible"] for v in violations)==4

    # Exact witness from R29.
    witness=(0,0,1,0,0,1,1)
    outcomes={apply_schedule(witness,s) for s in range(6)}
    assert len(outcomes)>1

    result={
        "status":"PASS",
        "visible_world_states":len(WORLDS),
        "selector_states":len(ORDERS),
        "extended_states":len(ext_states),
        "extended_update_bijective":True,
        "visible_states_with_selector_dependent_next":len(violations),
        "max_distinct_next_visible_from_one_visible_state":
            max(v["distinct_next_visible"] for v in violations),
        "claim":(
            "Making event-selection state part of the represented world restores "
            "a closed deterministic dynamics. Forgetting that selector makes "
            "the same visible boundary open/non-Markovian again."
        ),
        "consequence":(
            "The scheduler need not remain an external analyst object in a "
            "complete theory, but its physical state and update law must then "
            "be generated as part of the world rather than silently assumed."
        ),
        "not_claimed":[
            "six selector states are minimal",
            "cyclic selector evolution is physical",
            "nature has a global scheduler",
            "this solves actual JA selection",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
