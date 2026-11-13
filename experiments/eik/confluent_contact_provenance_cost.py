#!/usr/bin/env python3
"""Eik R35 — provenance cost of confluent contact closure.

R34's local shortcut rewrite is confluent but irreversible when only the
terminal graph is retained.

Closure maps each initial graph to the union of cliques on its connected
components. Many distinct initial histories/configurations therefore collapse
to the same terminal graph.

For all 64 simple labelled graphs on four nodes:
- enumerate closure fibers exactly;
- count how many initial graphs map to each terminal closure;
- derive the minimum endpoint provenance bits needed to invert the closure:
      ceil(log2 |fiber|).

Largest fiber is K4, with 38 connected initial graphs -> at least 6 bits of
extra endpoint provenance if exact initial-graph recovery is required.

This is a lower bound only. Step-by-step rewrite provenance may cost more.

Status: finite combinatorial DER / exhaustive DEM / NEG.
"""

from __future__ import annotations

from itertools import combinations
from collections import defaultdict
from math import ceil, log2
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


def components(mask:int):
    unseen=set(range(N))
    comps=[]
    while unseen:
        start=next(iter(unseen))
        stack=[start]; comp=set()
        while stack:
            x=stack.pop()
            if x in comp: continue
            comp.add(x); unseen.discard(x)
            for a,b in graph_edges(mask):
                if a==x and b not in comp: stack.append(b)
                if b==x and a not in comp: stack.append(a)
        comps.append(tuple(sorted(comp)))
    return tuple(sorted(comps))


def closure(mask:int)->int:
    out=mask
    for comp in components(mask):
        for e in combinations(comp,2):
            out=add(out,e)
    return out


def edge_string(mask:int)->str:
    return ",".join(f"{a}{b}" for a,b in graph_edges(mask)) or "-"


def verify():
    fibers=defaultdict(list)
    for mask in range(1<<len(EDGES)):
        fibers[closure(mask)].append(mask)

    # Exact partition of 64 initial graphs.
    assert sum(len(v) for v in fibers.values())==64

    # Terminal closures correspond to set partitions of 4 vertices: Bell(4)=15.
    assert len(fibers)==15

    summary=[]
    for terminal,pre in sorted(fibers.items()):
        n=len(pre)
        bits=0 if n<=1 else ceil(log2(n))
        summary.append({
            "terminal_edges":edge_string(terminal),
            "component_sizes":sorted(map(len,components(terminal)),reverse=True),
            "preimage_graphs":n,
            "min_endpoint_provenance_bits":bits,
        })

    max_entry=max(summary,key=lambda x:x["preimage_graphs"])
    assert max_entry["preimage_graphs"]==38
    assert max_entry["min_endpoint_provenance_bits"]==6
    assert max_entry["terminal_edges"]=="01,02,03,12,13,23"

    # All connected labelled graphs map to K4; known exact count n=4 is 38,
    # here derived by enumeration rather than assumed.
    connected=sum(1 for m in range(64) if len(components(m))==1)
    assert connected==38

    # Demonstrate explicit many-to-one witness.
    path=0
    for e in ((0,1),(1,2),(2,3)):
        path=add(path,e)
    star=0
    for e in ((0,1),(0,2),(0,3)):
        star=add(star,e)
    assert path!=star
    assert closure(path)==closure(star)==(1<<len(EDGES))-1

    result={
        "status":"PASS",
        "initial_graphs":64,
        "distinct_terminal_closures":len(fibers),
        "connected_initial_graphs_mapping_to_K4":connected,
        "largest_closure_fiber":max_entry,
        "explicit_collision":{
            "path_initial":edge_string(path),
            "star_initial":edge_string(star),
            "same_terminal":edge_string(closure(path)),
        },
        "all_terminal_fibers":summary,
        "claim":(
            "Confluent contact closure removes scheduler dependence at the "
            "terminal macro level by merging many fine histories. Exact reversal "
            "therefore requires additional provenance that distinguishes the "
            "closure fiber. For K4 at least six bits of equivalent endpoint "
            "record are needed in this four-node representation."
        ),
        "not_claimed":[
            "provenance must literally be stored as binary bits",
            "six bits is enough for stepwise physical reversal",
            "irreversibility is thermodynamic entropy production",
            "the R34 closure rule is fundamental",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
