#!/usr/bin/env python3
r"""Eik R52 — provenance and reversibility do NOT imply local tomography.

Goal
----
Test a tempting GTRCM shortcut:

    reversible composition + exact provenance
        => every global distinction is recoverable from local perspectives.

Countermodel
------------
Fine composite state:
    (a,b,g)
where
    a,b are locally accessible subsystem bits,
    g is a physically retained global/provenance bit.

Allowed LOCAL reversible operations:
    flip A: (a,b,g)->(a XOR 1,b,g)
    flip B: (a,b,g)->(a,b XOR 1,g)
    swap AB:(a,b,g)->(b,a,g)

Local observations read only a and/or b.

All three operations preserve g exactly, so provenance is perfect and the
full dynamics is reversible. Yet for any two states that differ only in g,
EVERY finite sequence of allowed local operations produces identical local
transcripts. A global probe q_g reveals g immediately.

Thus:
- exact provenance can exist without local tomographic accessibility;
- reversible local composition can have a globally real degree of freedom
  invisible to all local histories;
- local tomography needs an additional physical principle.

Status: REP / exact DER / exhaustive DEM / NEG.
"""

from __future__ import annotations
from itertools import product
from collections import deque
import json

State = tuple[int, int, int]
STATES = tuple(product((0, 1), repeat=3))


def flip_a(s: State) -> State:
    a,b,g=s
    return (a ^ 1,b,g)


def flip_b(s: State) -> State:
    a,b,g=s
    return (a,b ^ 1,g)


def swap_ab(s: State) -> State:
    a,b,g=s
    return (b,a,g)


OPS = {
    "A": flip_a,
    "B": flip_b,
    "S": swap_ab,
}


def local_obs(s: State) -> tuple[int,int]:
    return s[0],s[1]


def global_probe(s: State) -> int:
    return s[2]


def apply_word(s: State, word: tuple[str,...]) -> State:
    x=s
    for letter in word:
        x=OPS[letter](x)
    return x


def transcript(s: State, word: tuple[str,...]) -> tuple[tuple[int,int],...]:
    x=s
    out=[local_obs(x)]
    for letter in word:
        x=OPS[letter](x)
        out.append(local_obs(x))
    return tuple(out)


def generated_transformations():
    """Exact closure of the local operation semigroup as state permutations."""
    identity=tuple(STATES)
    generators=[]
    for op in OPS.values():
        generators.append(tuple(op(s) for s in STATES))

    def compose(p,q):
        # p after q
        index={s:i for i,s in enumerate(STATES)}
        return tuple(p[index[q[i]]] for i in range(len(STATES)))

    seen={identity}
    q=deque([identity])
    while q:
        cur=q.popleft()
        for gen in generators:
            nxt=compose(gen,cur)
            if nxt not in seen:
                seen.add(nxt)
                q.append(nxt)
    return seen


def verify():
    # Every primitive operation is bijective and preserves g.
    for op in OPS.values():
        assert len({op(s) for s in STATES})==len(STATES)
        assert all(op(s)[2]==s[2] for s in STATES)

    group=generated_transformations()
    assert len(group)==8  # D8-like action on the four local (a,b) states

    # Every generated local transformation preserves g.
    index={s:i for i,s in enumerate(STATES)}
    for p in group:
        for i,s in enumerate(STATES):
            assert p[i][2]==s[2]

    # All g-twins are indistinguishable under every generated local transform.
    twin_pairs=[]
    for a,b in product((0,1),repeat=2):
        x=(a,b,0)
        y=(a,b,1)
        twin_pairs.append((x,y))
        for p in group:
            assert local_obs(p[index[x]])==local_obs(p[index[y]])
        assert global_probe(x)!=global_probe(y)

    # Exhaust explicit words up to depth 8 as a transcript-level check.
    word_checks=0
    frontier=[()]
    all_words=[]
    for depth in range(9):
        if depth==0:
            current=[()]
        else:
            current=[
                w+(letter,)
                for w in frontier
                for letter in OPS
            ]
        all_words.extend(current)
        frontier=current
    for x,y in twin_pairs:
        for w in all_words:
            assert transcript(x,w)==transcript(y,w)
            word_checks+=1

    # Provenance is not merely mathematically present: it can be read globally.
    assert all(global_probe(x)!=global_probe(y) for x,y in twin_pairs)

    result={
        "status":"PASS",
        "fine_states":len(STATES),
        "local_reversible_generators":list(OPS),
        "generated_local_transformations":len(group),
        "global_provenance_bit_exactly_preserved":True,
        "g_twin_pairs":len(twin_pairs),
        "local_word_depth_checked":8,
        "local_transcript_twin_checks":word_checks,
        "all_local_histories_blind_to_g":True,
        "global_probe_separates_g":True,
        "claim":(
            "Reversibility, exact causal provenance and arbitrarily long local "
            "histories do not force local tomography. A global physical degree "
            "can remain perfectly preserved and globally measurable while every "
            "allowed local response is identical."
        ),
        "gtrcm_consequence":(
            "P7/provenance-correctability cannot by itself derive complex "
            "locally-tomographic quantum theory. Any local-tomography principle "
            "would be an additional physical restriction and risks excluding "
            "GTRCM's own constitutive-but-locally-unindividuated differences."
        ),
        "not_claimed":[
            "real composites contain literal hidden bits",
            "real quantum theory is this classical countermodel",
            "local tomography is false in nature",
            "global probes are always physically available",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
