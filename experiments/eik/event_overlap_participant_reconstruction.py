#!/usr/bin/env python3
"""Eik R86 — event-overlap reconstruction without primitive participants.

Question
--------
Suppose the representation starts with contact EVENTS, not participant nodes.
Keep only which events overlap pairwise (two events overlap when they share a
participant in a hidden root representation).

Can the participant structure be recovered?

This is the finite line-graph reconstruction problem.  We exhaust every
connected simple graph with 2..4 temporary root vertices and at least one edge.
Temporary labels are quotiented by graph isomorphism.

Results expected/checked
------------------------
1. Pairwise event overlap reconstructs the connected root up to isomorphism
   except for the Whitney collision:
       triangle K3  <->  claw K1,3.
   Both have event-overlap graph K3.
2. Add ONE higher-order relation on event triples:
       common3(e1,e2,e3) = the three events share one common participant.
   Then the triangle/claw collision disappears in the whole exhausted domain.

GTRCM reading
-------------
Pairwise relationing can determine participant-like relata almost everywhere,
but not universally.  Global individuation requires higher-order incidence /
provenance in the exceptional case.  The added information is about EVENTS
sharing a common locus; it does not name the participant in advance.

This is known Whitney/Krausz line-graph mathematics used as a GTRCM probe.
No mathematical priority is claimed.

Status: known DER / exhaustive DEM / NEG against pairwise-only individuation.
"""

from __future__ import annotations

from itertools import combinations, permutations
from collections import defaultdict
import json


def edge_list(n: int):
    return tuple(combinations(range(n), 2))


def edges_from_mask(n: int, mask: int):
    E = edge_list(n)
    return tuple(E[i] for i in range(len(E)) if mask & (1 << i))


def degree_sequence(n: int, edges):
    d = [0] * n
    for a, b in edges:
        d[a] += 1
        d[b] += 1
    return tuple(sorted(d, reverse=True))


def connected(n: int, edges) -> bool:
    if n == 0:
        return True
    adj = [set() for _ in range(n)]
    for a, b in edges:
        adj[a].add(b)
        adj[b].add(a)
    seen = {0}
    stack = [0]
    while stack:
        x = stack.pop()
        for y in adj[x]:
            if y not in seen:
                seen.add(y)
                stack.append(y)
    return len(seen) == n


def relabel_edges(edges, p):
    return tuple(sorted((min(p[a], p[b]), max(p[a], p[b])) for a, b in edges))


def canonical_root(n: int, edges):
    return min(relabel_edges(edges, p) for p in permutations(range(n)))


def line_adjacency(edges):
    m = len(edges)
    pairs = set()
    for i, j in combinations(range(m), 2):
        if set(edges[i]) & set(edges[j]):
            pairs.add((i, j))
    return pairs


def common3_relation(edges):
    triples = set()
    for i, j, k in combinations(range(len(edges)), 3):
        common = set(edges[i]) & set(edges[j]) & set(edges[k])
        if common:
            triples.add((i, j, k))
    return triples


def encode_relations(m: int, pair_rel, triple_rel=None, perm=None):
    if perm is None:
        perm = tuple(range(m))
    inv = [0] * m
    for old, new in enumerate(perm):
        inv[new] = old

    bits = []
    for i, j in combinations(range(m), 2):
        oi, oj = inv[i], inv[j]
        key = tuple(sorted((oi, oj)))
        bits.append(1 if key in pair_rel else 0)

    if triple_rel is not None:
        for i, j, k in combinations(range(m), 3):
            old = tuple(sorted((inv[i], inv[j], inv[k])))
            bits.append(1 if old in triple_rel else 0)

    return tuple(bits)


def canonical_event_signature(edges, include_common3: bool):
    m = len(edges)
    pair_rel = line_adjacency(edges)
    triple_rel = common3_relation(edges) if include_common3 else None
    return min(
        encode_relations(m, pair_rel, triple_rel, p)
        for p in permutations(range(m))
    )


def graph_name(n: int, edges):
    deg = degree_sequence(n, edges)
    if n == 3 and len(edges) == 3 and deg == (2, 2, 2):
        return "K3_triangle"
    if n == 4 and len(edges) == 3 and deg == (3, 1, 1, 1):
        return "K1,3_claw"
    return f"n{n}_m{len(edges)}_deg{deg}"


def verify():
    roots = {}

    for n in range(2, 5):
        E = edge_list(n)
        for mask in range(1, 1 << len(E)):
            edges = edges_from_mask(n, mask)
            if not connected(n, edges):
                continue
            canon = canonical_root(n, edges)
            roots[(n, canon)] = canon

    # Isomorphism classes of connected roots in the exhausted domain.
    root_records = []
    for (n, canon), edges in sorted(roots.items(), key=lambda x: (x[0][0], len(x[0][1]), x[0][1])):
        root_records.append({
            "n": n,
            "edges": edges,
            "m": len(edges),
            "degree_sequence": degree_sequence(n, edges),
            "name": graph_name(n, edges),
            "pair_signature": canonical_event_signature(edges, False),
            "pair_plus_common3_signature": canonical_event_signature(edges, True),
            "common3_count": len(common3_relation(edges)),
        })

    pair_groups = defaultdict(list)
    rich_groups = defaultdict(list)

    for r in root_records:
        # Event count is part of the event representation.
        pair_groups[(r["m"], r["pair_signature"])].append(r)
        rich_groups[(r["m"], r["pair_plus_common3_signature"])].append(r)

    pair_collisions = [
        group for group in pair_groups.values()
        if len(group) > 1
    ]
    rich_collisions = [
        group for group in rich_groups.values()
        if len(group) > 1
    ]

    # Exactly one non-isomorphic pairwise alias in this domain.
    assert len(pair_collisions) == 1
    collision = pair_collisions[0]
    names = {x["name"] for x in collision}
    assert names == {"K3_triangle", "K1,3_claw"}

    triangle = next(x for x in collision if x["name"] == "K3_triangle")
    claw = next(x for x in collision if x["name"] == "K1,3_claw")

    assert triangle["pair_signature"] == claw["pair_signature"]
    assert triangle["common3_count"] == 0
    assert claw["common3_count"] == 1
    assert triangle["pair_plus_common3_signature"] != claw["pair_plus_common3_signature"]

    # Higher-order common-incidence removes every collision in the exhausted domain.
    assert rich_collisions == []

    result = {
        "status": "PASS",
        "connected_unlabeled_roots_exhausted": len(root_records),
        "root_vertex_range": [2, 4],
        "pairwise_event_overlap_collision_classes": len(pair_collisions),
        "unique_pairwise_collision": [
            {
                "name": x["name"],
                "root_vertices": x["n"],
                "contact_events": x["m"],
                "degree_sequence": list(x["degree_sequence"]),
                "common_three_event_locus_count": x["common3_count"],
            }
            for x in collision
        ],
        "collisions_after_adding_common3": len(rich_collisions),
        "claim": (
            "In the exhausted connected simple-graph domain n=2..4, pairwise "
            "event overlap determines the hidden participant/contact root up to "
            "isomorphism except for exactly the Whitney triangle/claw alias. "
            "Adding whether triples of events share one common locus removes "
            "that alias without naming the locus in advance."
        ),
        "gtrcm_consequence": (
            "Participant-like relata can be largely reconstructed from relations "
            "among events rather than assumed first. But pairwise relationing is "
            "not universally sufficient: higher-order incidence/provenance can be "
            "physically necessary for global individuation."
        ),
        "remaining_gap": (
            "The test still assumes dyadic contact events and a hidden root only "
            "for validation. A full event-first GTRCM must generate the relevant "
            "higher-order overlap/continuation structure dynamically, not import "
            "participant identity through the validator."
        ),
        "not_claimed": [
            "nature is a simple graph",
            "contact events are fundamental indivisible objects",
            "common3 is the unique missing physical primitive",
            "participant identity is always reconstructible from finite event data",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True, default=list))
    return result


if __name__ == "__main__":
    verify()
