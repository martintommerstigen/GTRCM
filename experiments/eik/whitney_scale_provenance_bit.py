#!/usr/bin/env python3
"""Eik R91 — Whitney provenance bit makes event-as-relatum scale map reversible.

For a connected simple root graph G:
    S(G) = L(G)
turns contact events into new relata via the line graph.

Known Whitney theorem:
Connected simple roots are uniquely reconstructible from L(G), except
    K3  and  K1,3,
which both map to K3.

This finite script exhausts all connected unlabeled simple roots with 2..4
vertices, groups them by unlabeled line-graph signature, and measures the
scale-map fiber.  The general statement is known Whitney line-graph theory;
the finite audit is a reproducibility check, not a proof of the theorem.

Result in the exhausted domain:
- every line-graph fiber has size 1 except one fiber of size 2;
- that unique collision is K3 vs K1,3;
- one binary-equivalent provenance coordinate resolves the exceptional fiber.

GTRCM meaning:
A coarse event-as-relatum description can erase fine participant history.
Reversibility does not require a past container; it requires the lost
scale-fiber distinction to remain physically present somewhere.

Status: known Whitney theorem / finite exhaustive DEM / provenance DER.
"""

from __future__ import annotations
from itertools import combinations, permutations
from collections import defaultdict
from math import ceil, log2
import json


def all_edges(n):
    return tuple(combinations(range(n), 2))


def connected(n, edges):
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


def adjacency_bits(n, edges, p):
    inv = [0] * n
    for old, new in enumerate(p):
        inv[new] = old
    eset = {tuple(sorted(e)) for e in edges}
    return tuple(
        int(tuple(sorted((inv[i], inv[j]))) in eset)
        for i, j in combinations(range(n), 2)
    )


def canonical(n, edges):
    return min(adjacency_bits(n, edges, p) for p in permutations(range(n)))


def line_edges(edges):
    out = []
    for i, j in combinations(range(len(edges)), 2):
        if set(edges[i]) & set(edges[j]):
            out.append((i, j))
    return tuple(out)


def degrees(n, edges):
    d = [0] * n
    for a, b in edges:
        d[a] += 1
        d[b] += 1
    return tuple(sorted(d, reverse=True))


def name(n, edges):
    ds = degrees(n, edges)
    if n == 3 and len(edges) == 3 and ds == (2, 2, 2):
        return "K3_triangle"
    if n == 4 and len(edges) == 3 and ds == (3, 1, 1, 1):
        return "K1,3_claw"
    return f"n{n}_m{len(edges)}_deg{ds}"


def verify():
    roots = {}
    for n in range(2, 5):
        E = all_edges(n)
        for mask in range(1, 1 << len(E)):
            edges = tuple(E[i] for i in range(len(E)) if mask & (1 << i))
            if not connected(n, edges):
                continue
            roots.setdefault((n, canonical(n, edges)), edges)

    fibers = defaultdict(list)
    for (n, _), edges in roots.items():
        m = len(edges)
        L = line_edges(edges)
        sig = (m, canonical(m, L))
        fibers[sig].append({
            "n": n,
            "edges": edges,
            "name": name(n, edges),
            "degree_sequence": degrees(n, edges),
        })

    collisions = [v for v in fibers.values() if len(v) > 1]
    assert len(collisions) == 1
    collision = collisions[0]
    assert {x["name"] for x in collision} == {"K3_triangle", "K1,3_claw"}

    max_fiber = max(len(v) for v in fibers.values())
    max_bits = ceil(log2(max_fiber))
    assert max_fiber == 2
    assert max_bits == 1

    # Encode root isomorphism type by (line signature, fiber index).
    encoded = {}
    for sig, fiber in fibers.items():
        ordered = sorted(
            fiber,
            key=lambda x: (x["n"], x["name"], x["degree_sequence"]),
        )
        for idx, item in enumerate(ordered):
            key = (sig, idx)
            assert key not in encoded
            encoded[key] = (
                item["n"],
                item["name"],
                item["degree_sequence"],
            )
    assert len(encoded) == len(roots)

    hist = defaultdict(int)
    for fiber in fibers.values():
        hist[len(fiber)] += 1

    result = {
        "status": "PASS",
        "connected_unlabeled_roots_exhausted": len(roots),
        "root_vertex_range": [2, 4],
        "distinct_event_overlap_scale_states": len(fibers),
        "fiber_size_histogram": dict(sorted(hist.items())),
        "maximum_scale_fiber_size": max_fiber,
        "maximum_endpoint_provenance_bits_lower_bound": max_bits,
        "unique_nontrivial_fiber": [
            {
                "root": x["name"],
                "root_vertices": x["n"],
                "degree_sequence": list(x["degree_sequence"]),
            }
            for x in sorted(collision, key=lambda x: x["name"])
        ],
        "scale_state_plus_fiber_index_reconstructs_root_types": True,
        "claim": (
            "In the exhausted connected simple-root domain n=2..4, the "
            "event-as-relatum line-graph scale map is one-to-one on root "
            "isomorphism classes except for the Whitney triangle/claw fiber. "
            "One binary-equivalent present provenance coordinate resolves it."
        ),
        "general_known_result": (
            "Whitney's theorem gives the same unique connected ambiguity "
            "globally for simple graphs."
        ),
        "gtrcm_consequence": (
            "Cross-scale antibuilding can be reversible without keeping a past "
            "container if the current scale state retains the erased fiber "
            "distinction as present provenance."
        ),
        "not_claimed": [
            "one literal bit is nature's memory unit",
            "all physical incidence is simple-graph incidence",
            "isolated/unconnected structure is handled by this connected audit",
            "line-graph duality is already a fundamental GTRCM law",
        ],
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
