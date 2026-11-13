#!/usr/bin/env python3
"""Eik R90 — conditional cycle selection from event/participant duality.

Known theorem (Whitney/line-graph theory):
A connected simple graph G is isomorphic to its line graph L(G) iff G is a
cycle C_n (n>=3).

GTRCM use
---------
Interpret a local simple graph only as a REPRESENTATION:
- vertices = currently individuated participant-loci;
- edges    = dyadic contact events.

Line graph L(G):
- old EVENTS become the new relata;
- two new relata are related iff the old events shared a participant.

If one imposes the additional scale/duality condition

    G ~= L(G)

then the representation does not privilege "participant" versus "event":
re-describing contact events as relata returns the same relational form.

This script does NOT prove the general theorem. It exhaustively cross-checks
all connected simple labelled graphs with n=3..6 vertices and exactly n edges
(the edge-count equality is necessary for G ~= L(G)). Up to isomorphism, only
cycles survive.

Status: known theorem / finite exhaustive DEM / conditional GTRCM bridge.
"""

from __future__ import annotations

from itertools import combinations, permutations
from collections import defaultdict
import json


def all_edges(n):
    return tuple(combinations(range(n),2))


def edges_from_choice(E, choice):
    return tuple(E[i] for i in choice)


def connected(n, edges):
    adj=[set() for _ in range(n)]
    for a,b in edges:
        adj[a].add(b); adj[b].add(a)
    seen={0}; stack=[0]
    while stack:
        x=stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y); stack.append(y)
    return len(seen)==n


def adjacency_bits(n, edges, p=None):
    if p is None:
        p=tuple(range(n))
    inv=[0]*n
    for old,new in enumerate(p):
        inv[new]=old
    eset={tuple(sorted(e)) for e in edges}
    bits=[]
    for i,j in combinations(range(n),2):
        oi,oj=inv[i],inv[j]
        bits.append(1 if tuple(sorted((oi,oj))) in eset else 0)
    return tuple(bits)


def canonical_graph(n, edges):
    return min(adjacency_bits(n,edges,p) for p in permutations(range(n)))


def line_graph_edges(root_edges):
    out=[]
    m=len(root_edges)
    for i,j in combinations(range(m),2):
        if set(root_edges[i]) & set(root_edges[j]):
            out.append((i,j))
    return tuple(out)


def degree_sequence(n,edges):
    d=[0]*n
    for a,b in edges:
        d[a]+=1; d[b]+=1
    return tuple(sorted(d,reverse=True))


def verify():
    cases=[]
    total_labelled=0
    total_connected=0
    total_self_line=0

    for n in range(3,7):
        E=all_edges(n)
        iso_classes={}
        self_classes={}

        # G ~= L(G) requires |E(G)|=|V(G)|=n.
        for choice in combinations(range(len(E)), n):
            edges=edges_from_choice(E,choice)
            total_labelled+=1
            if not connected(n,edges):
                continue
            total_connected+=1

            canon=canonical_graph(n,edges)
            iso_classes.setdefault(canon,edges)

        for canon,edges in iso_classes.items():
            Ledges=line_graph_edges(edges)
            assert len(edges)==n
            assert len(Ledges) >= 0
            if canonical_graph(n,Ledges)==canon:
                self_classes[canon]=edges
                total_self_line+=1

        # Exactly one connected isomorphism type survives: C_n.
        assert len(self_classes)==1
        survivor=next(iter(self_classes.values()))
        deg=degree_sequence(n,survivor)
        assert deg==(2,)*n

        cases.append({
            "n":n,
            "labelled_graphs_with_n_edges_checked":len(list(combinations(range(len(E)),n))),
            "connected_isomorphism_classes_with_n_edges":len(iso_classes),
            "self_line_isomorphism_classes":len(self_classes),
            "survivor_degree_sequence":list(deg),
            "survivor":"C_"+str(n),
        })

    result={
        "status":"PASS",
        "vertex_counts_checked":[3,4,5,6],
        "labelled_candidate_graphs_checked":total_labelled,
        "connected_labelled_candidates":total_connected,
        "self_line_isomorphism_classes_total":total_self_line,
        "cases":cases,
        "claim":(
            "In the exhausted n=3..6 connected simple-graph domain, the only "
            "relational forms invariant up to isomorphism under exchanging "
            "participant-loci for contact-events via the line-graph operation "
            "are the cycles C_n, matching the known general theorem."
        ),
        "gtrcm_consequence":(
            "Conditionally, if a dyadic relational regime must not privilege "
            "relata over the events that relate them, self-duality under "
            "event-as-relatum reconstruction selects cyclic relational form. "
            "This gives an independent route toward the anonymous ring used in "
            "the relational phase construction."
        ),
        "critical_assumption":(
            "G ~= L(G) is an added physical scale-duality principle, not yet "
            "derived from P0-P11. Dyadic simple-graph incidence is also REP."
        ),
        "not_claimed":[
            "physical space is a graph cycle",
            "all scales must be exactly self-dual",
            "the line-graph operation is fundamental ontology",
            "phase or quantum theory follows from cycle selection alone",
        ],
    }
    print(json.dumps(result,indent=2,sort_keys=True))
    return result


if __name__=="__main__":
    verify()
