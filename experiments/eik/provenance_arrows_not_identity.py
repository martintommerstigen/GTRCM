#!/usr/bin/env python3
r"""Eik R41 — provenance arrows cannot be collapsed into person identity.

Minimal directed provenance DAG:

        A
       / \
      B   C
       \ /
        D
        |
        E

Interpretation:
A leaves two different downstream continuations B and C.
Their traces later both contribute to D; D contributes to E.

Three common attempts to turn provenance into "same identity" fail:

1. Directed reachability:
   reflexive/transitive, but not symmetric -> not an equivalence relation.

2. Weak connectivity (forget arrow directions):
   an equivalence relation, but collapses A,B,C,D,E into one identity.
   Siblings B,C become "same person" merely because they share ancestry or a
   later merger.

3. Mutual reachability / strongly connected components:
   an equivalence relation, but on an acyclic provenance graph every node is
   a singleton. It cannot represent ordinary temporal continuation at all.

Therefore provenance supplies causal ancestry/influence constraints, not a
person-equivalence relation. Any stronger cross-instance identity criterion
must add independent operative structure; the arrows themselves must be kept.

Status: graph-theoretic DER / DEM / NEG.
"""

from collections import defaultdict, deque
import json

NODES = ("A", "B", "C", "D", "E")
EDGES = (
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("C", "D"),
    ("D", "E"),
)


def adjacency(edges):
    out = defaultdict(set)
    for a, b in edges:
        out[a].add(b)
    return out


ADJ = adjacency(EDGES)


def reachable(a, b):
    if a == b:
        return True
    seen = {a}
    q = deque([a])
    while q:
        x = q.popleft()
        for y in ADJ[x]:
            if y == b:
                return True
            if y not in seen:
                seen.add(y)
                q.append(y)
    return False


def weak_components():
    und = defaultdict(set)
    for a, b in EDGES:
        und[a].add(b)
        und[b].add(a)
    seen = set()
    comps = []
    for start in NODES:
        if start in seen:
            continue
        comp = set()
        q = deque([start])
        seen.add(start)
        while q:
            x = q.popleft()
            comp.add(x)
            for y in und[x]:
                if y not in seen:
                    seen.add(y)
                    q.append(y)
        comps.append(comp)
    return comps


def mutual_reachability_classes():
    unassigned = set(NODES)
    classes = []
    while unassigned:
        a = next(iter(unassigned))
        cls = {b for b in NODES if reachable(a, b) and reachable(b, a)}
        classes.append(cls)
        unassigned -= cls
    return classes


def verify():
    # Directed ancestry behaves like a partial order on this DAG.
    assert reachable("A", "E")
    assert not reachable("E", "A")
    assert reachable("B", "D")
    assert reachable("C", "D")
    assert not reachable("B", "C")
    assert not reachable("C", "B")

    # So reachability is not symmetric and cannot itself be identity.
    reachability_symmetric = all(
        reachable(a, b) == reachable(b, a)
        for a in NODES for b in NODES
    )
    assert not reachability_symmetric

    # Forgetting arrows makes all five one connected identity class.
    weak = weak_components()
    assert len(weak) == 1
    assert weak[0] == set(NODES)
    assert "B" in weak[0] and "C" in weak[0]

    # Strongly-connected/mutual reachability gives only singletons on a DAG.
    strong = mutual_reachability_classes()
    assert len(strong) == len(NODES)
    assert all(len(c) == 1 for c in strong)

    result = {
        "status": "PASS",
        "nodes": list(NODES),
        "provenance_edges": [list(e) for e in EDGES],
        "directed_reachability_is_symmetric": False,
        "weak_connectivity_identity_classes": [sorted(c) for c in weak],
        "mutual_reachability_identity_classes": [sorted(c) for c in strong],
        "branch_witness": {
            "common_source": "A",
            "distinct_downstream": ["B", "C"],
            "B_reaches_C": reachable("B", "C"),
            "C_reaches_B": reachable("C", "B"),
        },
        "merge_witness": {
            "distinct_sources": ["B", "C"],
            "common_downstream": "D",
        },
        "claim": (
            "Causal provenance is directed ancestry/influence, not person "
            "identity. Symmetrizing it over-identifies branches and mergers; "
            "mutual reachability under-identifies ordinary acyclic continuation. "
            "Cross-instance identity therefore cannot be derived from provenance "
            "alone."
        ),
        "gtrcm_consequence": (
            "NAVN KAN PASSERE. PERSONER KAN IKKE. BEVAR PILENE is not merely "
            "a narrative convention: provenance and identity have different "
            "mathematical types."
        ),
    }
    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
