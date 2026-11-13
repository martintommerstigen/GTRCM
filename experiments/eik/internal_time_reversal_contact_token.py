#!/usr/bin/env python3
"""Eik R32 — internal time-reversal conjugacy of contact-token dynamics.

R31 world:
- four participant bits
- three mediator polarity bits
- token position p in Z3
- orientation d in {-1,+1}

Forward microstep U:
1. apply the oriented half-exchange F on edge p
2. move token p -> p+d mod 3

For the local half-exchange:
    mediator flip C_m satisfies C_m F C_m = F^{-1}.

Define global reversal R:
1. flip ALL mediator bits
2. flip token direction d -> -d
3. shift token position p -> p-d mod 3

The position shift makes R an involution and aligns the edge used by U^{-1}.

Exact theorem in this finite representation:
    R^2 = I
    R U R = U^{-1}

checked on all 128*6 = 768 extended states.

Therefore the law can be time-reversal symmetric while an actual history
carries a local orientation d and mediator polarities. The symmetry itself
does not select which orientation is actual.

Status: REP / exact DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations

from itertools import product
import json

World=tuple[int,int,int,int,int,int,int]
Ext=tuple[World,int,int]
WORLDS=tuple(product((0,1),repeat=7))
TOKENS=tuple((p,d) for p in range(3) for d in (-1,1))


def local_f(a:int,b:int,m:int):
    if a==b:
        return a,b,m
    if m==0:
        return a,b,1
    return b,a,0


def local_inv(a:int,b:int,m:int):
    # mediator flip conjugates forward to inverse
    a0,b0,m0=a,b,1-m
    a1,b1,m1=local_f(a0,b0,m0)
    return a1,b1,1-m1


def edge(w:World,e:int,inverse:bool=False)->World:
    nodes=list(w[:4]); meds=list(w[4:])
    fun=local_inv if inverse else local_f
    a,b,m=fun(nodes[e],nodes[e+1],meds[e])
    nodes[e],nodes[e+1],meds[e]=a,b,m
    return tuple(nodes+meds)  # type: ignore[return-value]


def U(x:Ext)->Ext:
    w,p,d=x
    return edge(w,p,False),(p+d)%3,d


def Uinv(x:Ext)->Ext:
    w,p,d=x
    prev=(p-d)%3
    return edge(w,prev,True),prev,d


def reverse(x:Ext)->Ext:
    w,p,d=x
    nodes=w[:4]
    meds=tuple(1-m for m in w[4:])
    return tuple(nodes+meds),(p-d)%3,-d  # type: ignore[return-value]


def verify():
    states=[(w,p,d) for w in WORLDS for p,d in TOKENS]
    assert len(states)==768

    # local inverse exact on all 8 local states
    for a,b,m in product((0,1),repeat=3):
        assert local_inv(*local_f(a,b,m))==(a,b,m)
        assert local_f(*local_inv(a,b,m))==(a,b,m)

    assert all(Uinv(U(x))==x for x in states)
    assert all(U(Uinv(x))==x for x in states)
    assert all(reverse(reverse(x))==x for x in states)

    # Main conjugacy.
    assert all(reverse(U(reverse(x)))==Uinv(x) for x in states)

    # Reversal changes orientation for every state.
    assert all(reverse(x)[2]==-x[2] for x in states)

    result={
        "status":"PASS",
        "extended_states_checked":len(states),
        "reversal_is_involution":True,
        "forward_update_bijective":True,
        "conjugacy":"R U R = U^{-1}",
        "reversal_action":{
            "participant_bits":"unchanged",
            "all_mediator_polarities":"flipped",
            "token_direction":"d -> -d",
            "token_position":"p -> p-d mod 3",
        },
        "claim":(
            "The contact-token dynamics admits an exact internal time-reversal "
            "involution. A time-symmetric law can therefore coexist with "
            "orientation carried by the actual state/history rather than an "
            "external master clock."
        ),
        "not_claimed":[
            "this is physical CPT or quantum time reversal",
            "the actual arrow of time is derived",
            "mediator bits are fundamental time degrees",
            "thermodynamic irreversibility follows",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
