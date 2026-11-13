#!/usr/bin/env python3
"""Eik R36 — history as a present fiber coordinate.

Use R34/R35 graph closure on four labelled nodes.

The coarse map
    q(G) = closure(G)
is many-to-one.

For each closure fiber q^{-1}(C), order the fine graphs canonically and define
    r(G) = rank of G inside its closure fiber.

Then
    G  <->  (C=q(G), r=r(G))
is an exact bijection.

Interpretation:
- C is the present coarse macrostate.
- r is not a "past container"; it is a present distinction inside the fiber
  that the coarse description ignores.
- If r remains physically available, exact fine provenance can be recovered.
- If r is erased/ignored, different histories become selectively indifferent
  at the macro boundary.

Status: standard quotient/fiber factorization / exact DEM / DER interpretation.
"""

from __future__ import annotations

from itertools import combinations
from collections import defaultdict
import json

N=4
EDGES=tuple(combinations(range(N),2))
IDX={e:i for i,e in enumerate(EDGES)}


def has(mask,e):
    return bool(mask & (1<<IDX[e]))


def add(mask,e):
    return mask | (1<<IDX[e])


def graph_edges(mask):
    return [e for e in EDGES if has(mask,e)]


def components(mask):
    unseen=set(range(N)); comps=[]
    while unseen:
        seed=next(iter(unseen)); stack=[seed]; comp=set()
        while stack:
            x=stack.pop()
            if x in comp: continue
            comp.add(x); unseen.discard(x)
            for a,b in graph_edges(mask):
                if a==x and b not in comp: stack.append(b)
                elif b==x and a not in comp: stack.append(a)
        comps.append(tuple(sorted(comp)))
    return tuple(sorted(comps))


def closure(mask):
    out=mask
    for comp in components(mask):
        for e in combinations(comp,2):
            out=add(out,e)
    return out


def edge_string(mask):
    return ",".join(f"{a}{b}" for a,b in graph_edges(mask)) or "-"


def verify():
    fibers=defaultdict(list)
    for g in range(64):
        fibers[closure(g)].append(g)
    for C in fibers:
        fibers[C].sort()

    encode={}
    decode={}
    for C,graphs in fibers.items():
        for rank,g in enumerate(graphs):
            pair=(C,rank)
            assert pair not in decode
            encode[g]=pair
            decode[pair]=g

    assert len(encode)==64
    assert len(decode)==64
    assert all(decode[encode[g]]==g for g in range(64))

    K4=63
    assert len(fibers[K4])==38
    ranks=[encode[g][1] for g in fibers[K4]]
    assert ranks==list(range(38))

    # Same macro now, different present provenance coordinates.
    path=0
    for e in ((0,1),(1,2),(2,3)): path=add(path,e)
    star=0
    for e in ((0,1),(0,2),(0,3)): star=add(star,e)
    assert closure(path)==closure(star)==K4
    assert encode[path][1] != encode[star][1]

    fiber_sizes=sorted(len(v) for v in fibers.values())

    result={
        "status":"PASS",
        "fine_graphs":64,
        "macro_closures":len(fibers),
        "exact_encoding_pairs":len(encode),
        "fiber_sizes_sorted":fiber_sizes,
        "K4_fiber_size":len(fibers[K4]),
        "same_macro_different_provenance_example":{
            "macro_closure":edge_string(K4),
            "path_graph":edge_string(path),
            "path_fiber_rank":encode[path][1],
            "star_graph":edge_string(star),
            "star_fiber_rank":encode[star][1],
        },
        "claim":(
            "A coarse present state plus a present within-fiber provenance "
            "coordinate exactly reconstructs the fine state. History need not "
            "be represented as an existing past container; it can be current "
            "fine structure erased only by the chosen coarse projection."
        ),
        "not_claimed":[
            "fiber rank is a physically natural memory encoding",
            "all past facts are recoverable from present reality",
            "the graph closure is fundamental physics",
            "provenance alone defines subject identity",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
