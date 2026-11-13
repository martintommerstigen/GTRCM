#!/usr/bin/env python3
"""Eik R34 — scheduler-free contact generation by a confluent local rewrite.

Finite graph representation on four participant labels.

Local rewrite:
    if edges {i,j} and {j,k} exist and {i,k} does not,
    add {i,k}.

Interpretation:
A two-contact path can make its endpoints directly contactable at the next
organizational level.

Properties tested exhaustively over all 2^6=64 simple graphs:
1. Rewrite is local in the graph pattern and has no target graph parameter.
2. All possible rewrite orders terminate.
3. Every rewrite order from the same initial graph reaches the SAME terminal
   closure (confluence).
4. The rule is equivariant under all 4! node relabelings.
5. A path 0-1-2-3 generates a direct 0-3 relation through closure.

This is a construction proof that contact repertoire can grow without an
external event scheduler IF the rewrite system is confluent.

Critical limitations:
- graph nodes are already individuated REP;
- edge creation is irreversible unless provenance is retained;
- the shortcut rule is assumed, not derived from P0;
- complete-clique closure is probably not physical as a universal law.

Status: REP / exact DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations

from functools import lru_cache
from itertools import combinations, permutations
import json

N=4
EDGES=tuple(combinations(range(N),2))
EDGE_INDEX={e:i for i,e in enumerate(EDGES)}


def canon_edge(a:int,b:int):
    return (a,b) if a<b else (b,a)


def has(mask:int,e:tuple[int,int])->bool:
    return bool(mask & (1<<EDGE_INDEX[e]))


def add(mask:int,e:tuple[int,int])->int:
    return mask | (1<<EDGE_INDEX[e])


def graph_edges(mask:int):
    return [e for e in EDGES if has(mask,e)]


def available_rewrites(mask:int):
    """Return distinct shortcut edges currently generatable."""
    out=set()
    for i,j,k in permutations(range(N),3):
        if i==k:
            continue
        e1=canon_edge(i,j)
        e2=canon_edge(j,k)
        e3=canon_edge(i,k)
        if has(mask,e1) and has(mask,e2) and not has(mask,e3):
            out.add(e3)
    return tuple(sorted(out))


@lru_cache(None)
def terminal_masks(mask:int)->frozenset[int]:
    moves=available_rewrites(mask)
    if not moves:
        return frozenset({mask})
    out=set()
    for e in moves:
        out.update(terminal_masks(add(mask,e)))
    return frozenset(out)


def relabel_mask(mask:int,p:tuple[int,...])->int:
    out=0
    for a,b in graph_edges(mask):
        out=add(out,canon_edge(p[a],p[b]))
    return out


def closure(mask:int)->int:
    terms=terminal_masks(mask)
    assert len(terms)==1
    return next(iter(terms))


def verify():
    # Exhaustive confluence over every simple graph on four labelled nodes.
    data=[]
    for mask in range(1<<len(EDGES)):
        terms=terminal_masks(mask)
        assert len(terms)==1
        final=next(iter(terms))
        data.append({
            "initial_edges":len(graph_edges(mask)),
            "final_edges":len(graph_edges(final)),
            "edges_added":len(graph_edges(final))-len(graph_edges(mask)),
        })

    # Relabel equivariance of the closure map.
    perms=tuple(permutations(range(N)))
    for mask in range(1<<len(EDGES)):
        for p in perms:
            assert closure(relabel_mask(mask,p)) == relabel_mask(closure(mask),p)

    # Path 0-1-2-3.
    path=0
    for e in ((0,1),(1,2),(2,3)):
        path=add(path,e)
    final=closure(path)
    assert has(final,(0,3))
    assert len(graph_edges(final))==6  # K4

    result={
        "status":"PASS",
        "nodes":N,
        "possible_edges":len(EDGES),
        "initial_graphs_checked":1<<len(EDGES),
        "node_relabelings_checked_per_graph":len(perms),
        "all_rewrite_orders_confluent":True,
        "path_0123_initial_edges":[[0,1],[1,2],[2,3]],
        "path_0123_terminal_edges":[list(e) for e in graph_edges(final)],
        "direct_03_generated":True,
        "edge_addition_histogram":{
            str(k):sum(1 for x in data if x["edges_added"]==k)
            for k in sorted({x["edges_added"] for x in data})
        },
        "claim":(
            "A local, relabel-equivariant and confluent rewrite can generate "
            "new effective contacts without an external scheduler or target "
            "configuration. Confluence makes rewrite order selectively "
            "indifferent to the terminal contact closure."
        ),
        "not_claimed":[
            "this shortcut rewrite is nature's contact law",
            "irreversible edge addition is fundamental",
            "participants are primitive nodes",
            "finite graph closure derives spacetime",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
