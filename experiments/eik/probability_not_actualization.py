#!/usr/bin/env python3
r"""Eik R60 — Born-like measure does not determine the actualization mechanism.

Physical selector substrate
---------------------------
Let a retained selector state s live on a 6-cycle C6. The cycle adjacency is
physical structure, so the natural relabeling/gauge group is the dihedral group
D6, not arbitrary S6.

A binary record bit r starts ready at r=0. For a chosen trigger set T of exactly
two selector states define the reversible record coupling

    U_T(s,r) = (s, r XOR 1[s in T]).

Under a uniform selector ensemble:
    P(r flips) = |T|/6 = 1/3
for EVERY two-element trigger set.

However two-element subsets of C6 fall into three inequivalent D6 orbits:
- adjacent pair, cyclic separation 1;
- next-nearest pair, separation 2;
- opposite pair, separation 3.

These selector mechanisms are not related by the physical automorphisms of the
seed cycle, yet they produce the same macro probability 1/3.

Therefore even an exact probability law does not determine:
- the current selector state s;
- which reversible selector coupling T is physical;
- which outcome becomes actual on one run.

Status: finite graph/group DER / exhaustive DEM / NEG.
"""

from __future__ import annotations
from itertools import combinations
from collections import defaultdict
import json

N=6
SEEDS=tuple(range(N))
TRIGGERS=tuple(combinations(SEEDS,2))


def rot(k):
    return tuple((i+k)%N for i in SEEDS)


def refl(k):
    # i -> k-i mod N
    return tuple((k-i)%N for i in SEEDS)


D6=tuple(dict.fromkeys([rot(k) for k in range(N)] +
                       [refl(k) for k in range(N)]))
assert len(D6)==12


def transform_set(T,p):
    return tuple(sorted(p[i] for i in T))


def orbit(T):
    return frozenset(transform_set(T,p) for p in D6)


def separation(T):
    a,b=T
    d=(b-a)%N
    return min(d,N-d)


def U(T,s,r):
    return s, r ^ int(s in T)


def verify():
    # Every record coupling is a bijective involution on 12 fine states.
    fine_states=[(s,r) for s in SEEDS for r in (0,1)]
    for T in TRIGGERS:
        images={U(T,s,r) for s,r in fine_states}
        assert len(images)==len(fine_states)
        assert all(U(T,*U(T,s,r))==(s,r) for s,r in fine_states)

    # Uniform ready-record probability is 1/3 for all mechanisms.
    probs={}
    for T in TRIGGERS:
        flips=sum(1 for s in SEEDS if U(T,s,0)[1]==1)
        probs[T]=(flips,N)
        assert flips==2

    # Compute physical mechanism classes under D6.
    unassigned=set(TRIGGERS)
    orbits=[]
    while unassigned:
        T=min(unassigned)
        O=orbit(T)
        orbits.append(O)
        unassigned-=set(O)

    assert len(orbits)==3
    orbit_data=[]
    for O in sorted(orbits,key=lambda o:separation(min(o))):
        seps={separation(T) for T in O}
        assert len(seps)==1
        sep=next(iter(seps))
        orbit_data.append({
            "cyclic_separation":sep,
            "mechanisms":len(O),
            "representative":list(min(O)),
            "uniform_flip_probability":"1/3",
        })

    assert [x["cyclic_separation"] for x in orbit_data]==[1,2,3]
    assert sum(x["mechanisms"] for x in orbit_data)==len(TRIGGERS)==15

    # Same current selector state can actualize differently under inequivalent
    # mechanisms with the same macro probability.
    reps={x["cyclic_separation"]:tuple(x["representative"]) for x in orbit_data}
    witness_seed=0
    outcomes={
        sep:U(T,witness_seed,0)[1]
        for sep,T in reps.items()
    }
    # Representatives chosen lexicographically may not all differ at seed 0;
    # search a seed and pair of inequivalent reps that do.
    actualization_witness=None
    for s in SEEDS:
        vals={sep:U(T,s,0)[1] for sep,T in reps.items()}
        if len(set(vals.values()))>1:
            actualization_witness={"seed":s,"outcomes_by_orbit":vals}
            break
    assert actualization_witness is not None

    result={
        "status":"PASS",
        "selector_cycle_states":N,
        "physical_seed_symmetries_D6":len(D6),
        "two_state_trigger_mechanisms":len(TRIGGERS),
        "all_couplings_reversible_involutions":True,
        "all_uniform_macro_probabilities":"1/3",
        "D6_inequivalent_mechanism_orbits":orbit_data,
        "actualization_witness":actualization_witness,
        "claim":(
            "The same exact macro probability can arise from multiple reversible "
            "selector mechanisms that are inequivalent even after quotienting by "
            "the physical symmetry of the selector substrate. Probability does "
            "not determine the actualization mechanism or single-run JA."
        ),
        "gtrcm_consequence":(
            "Even a successful Born derivation would remain downstream of P9. "
            "It constrains event frequencies/weights, not why this actual event "
            "rather than another becomes the present consequence. GTRCM still "
            "needs either a generated selector state/dynamics or a genuinely "
            "stochastic actualization rule whose probability law is itself Born."
        ),
        "not_claimed":[
            "nature has a C6 hidden selector",
            "quantum outcomes are deterministic hidden variables",
            "Born probabilities are rational 1/3 only",
            "the three D6 orbits exhaust all possible physical actualizers",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
