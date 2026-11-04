#!/usr/bin/env python3
"""Eik R38 — anonymous reversible contact birth with relational token.

Goal
----
Break one specific hidden assumption in earlier GTRCM toy models:
node *names* should not carry physical meaning.

Representation
--------------
Four temporary vertex labels are used only as coordinates. Physical claims must
be equivariant under every permutation of these labels.

Each undirected edge is in one of three states:
  0 = absent
  P = primitive/current support contact
  G = generated shortcut contact

P-edges are held fixed in this minimal test. G-edges are reversible contact
records. A physical selector/token is an ordered triple (i,j,k) of distinct
vertices. It denotes a local oriented wedge, not a global node name.

One microstep
-------------
1. If P(i,j) and P(j,k) exist and P(i,k) does not, toggle G(i,k).
2. Move the token
       (i,j,k) -> (j,k,l)
   where l is the unique fourth vertex.

The token move is relational and permutation-equivariant. The shortcut toggle
is an involution conditioned only on unchanged P and the previous token wedge.
Therefore the full update is bijective.

What this demonstrates
----------------------
- New *macro contact* can be generated without an external scheduler or target
  graph.
- Temporary vertex labels are gauge: the complete dynamics commutes with S4.
- The dynamics descends to unlabeled/token-marked graph isomorphism classes.
- Forgetting the physical token generally destroys closure.

What it does NOT demonstrate
----------------------------
- creation/destruction of the underlying vertex carriers;
- nature's contact law;
- a fundamental graph ontology;
- spontaneous generation of the token or P-support;
- quantum theory, spacetime, or phenomenal subjectivity.

Status: REP / exact DER / exhaustive DEM / OPEN.
"""

from __future__ import annotations

from itertools import combinations, permutations
import json

N = 4
VERTICES = tuple(range(N))
EDGES = tuple(combinations(VERTICES, 2))
EDGE_INDEX = {e: i for i, e in enumerate(EDGES)}
PERMS = tuple(permutations(VERTICES))
TOKENS = tuple(permutations(VERTICES, 3))

State = tuple[int, int, tuple[int, int, int]]  # Pmask, Gmask, token


def edge(a: int, b: int) -> tuple[int, int]:
    return (a, b) if a < b else (b, a)


def has(mask: int, e: tuple[int, int]) -> bool:
    return bool(mask & (1 << EDGE_INDEX[e]))


def toggle(mask: int, e: tuple[int, int]) -> int:
    return mask ^ (1 << EDGE_INDEX[e])


def other(token: tuple[int, int, int]) -> int:
    missing = set(VERTICES) - set(token)
    assert len(missing) == 1
    return next(iter(missing))


def token_step(token: tuple[int, int, int]) -> tuple[int, int, int]:
    i, j, k = token
    return (j, k, other(token))


def token_inverse(token: tuple[int, int, int]) -> tuple[int, int, int]:
    a, b, c = token
    return (other(token), a, b)


def valid(P: int, G: int) -> bool:
    return (P & G) == 0


def support_toggle_edge(P: int, token: tuple[int, int, int]):
    i, j, k = token
    e1 = edge(i, j)
    e2 = edge(j, k)
    shortcut = edge(i, k)
    if has(P, e1) and has(P, e2) and not has(P, shortcut):
        return shortcut
    return None


def step(state: State) -> State:
    P, G, token = state
    e = support_toggle_edge(P, token)
    if e is not None:
        G = toggle(G, e)
    return P, G, token_step(token)


def inverse_step(state: State) -> State:
    P, G, token_now = state
    token_prev = token_inverse(token_now)
    e = support_toggle_edge(P, token_prev)
    if e is not None:
        G = toggle(G, e)
    return P, G, token_prev


def relabel_mask(mask: int, p: tuple[int, ...]) -> int:
    out = 0
    for e in EDGES:
        if has(mask, e):
            re = edge(p[e[0]], p[e[1]])
            out |= 1 << EDGE_INDEX[re]
    return out


def relabel(state: State, p: tuple[int, ...]) -> State:
    P, G, token = state
    return (
        relabel_mask(P, p),
        relabel_mask(G, p),
        tuple(p[x] for x in token),  # type: ignore[arg-type]
    )


def all_states() -> tuple[State, ...]:
    out = []
    # Each edge independently has state 0/P/G: 3^6 graph states.
    for P in range(1 << len(EDGES)):
        for G in range(1 << len(EDGES)):
            if not valid(P, G):
                continue
            for token in TOKENS:
                out.append((P, G, token))
    return tuple(out)


def canonical(state: State) -> State:
    return min(relabel(state, p) for p in PERMS)


def direct_contact(P: int, G: int, a: int, b: int) -> bool:
    e = edge(a, b)
    return has(P, e) or has(G, e)


def verify() -> dict:
    states = all_states()
    assert len(states) == (3 ** len(EDGES)) * len(TOKENS)
    state_set = set(states)

    # Exact reversibility.
    images = {step(s) for s in states}
    assert len(images) == len(states)
    assert images == state_set
    assert all(inverse_step(step(s)) == s for s in states)
    assert all(step(inverse_step(s)) == s for s in states)

    # Exact S4 equivariance: labels are coordinate gauge.
    eq_checks = 0
    for s in states:
        for p in PERMS:
            assert step(relabel(s, p)) == relabel(step(s), p)
            eq_checks += 1

    # Orbit / unlabeled quotient.
    orbit_reps = {}
    for s in states:
        orbit_reps.setdefault(canonical(s), 0)
        orbit_reps[canonical(s)] += 1

    quotient_next = {}
    for rep in orbit_reps:
        nxt = canonical(step(rep))
        quotient_next[rep] = nxt
    assert all(nxt in orbit_reps for nxt in quotient_next.values())

    # Count actual macro-contact births/deletions.
    births = 0
    deaths = 0
    inactive = 0
    for s in states:
        P, G, token = s
        i, _, k = token
        before = direct_contact(P, G, i, k)
        e = support_toggle_edge(P, token)
        after_state = step(s)
        after = direct_contact(after_state[0], after_state[1], i, k)
        if e is None:
            assert before == after
            inactive += 1
        elif (not before) and after:
            births += 1
        elif before and (not after):
            deaths += 1
        else:
            raise AssertionError("toggle event did not change endpoint contact")
    assert births == deaths
    assert births > 0

    # Forget the token and test closure of the graph-only boundary.
    graph_to_next_graphs: dict[tuple[int, int], set[tuple[int, int]]] = {}
    for P in range(1 << len(EDGES)):
        for G in range(1 << len(EDGES)):
            if not valid(P, G):
                continue
            key = (P, G)
            outs = set()
            for token in TOKENS:
                P2, G2, _ = step((P, G, token))
                outs.add((P2, G2))
            graph_to_next_graphs[key] = outs

    open_graph_boundaries = sum(1 for outs in graph_to_next_graphs.values()
                                if len(outs) > 1)
    max_next_graphs = max(len(outs) for outs in graph_to_next_graphs.values())
    assert open_graph_boundaries > 0
    assert max_next_graphs > 1

    # Concrete gauge-invariant birth witness: an oriented token wedge with two
    # support contacts and absent shortcut gains direct endpoint contact.
    witness = None
    for s in states:
        P, G, token = s
        e = support_toggle_edge(P, token)
        if e is None or has(G, e):
            continue
        i, _, k = token
        if not direct_contact(P, G, i, k):
            s2 = step(s)
            if direct_contact(s2[0], s2[1], i, k):
                witness = (s, s2)
                break
    assert witness is not None

    result = {
        "status": "PASS",
        "temporary_labelled_states": len(states),
        "edge_state_count": 3 ** len(EDGES),
        "token_states": len(TOKENS),
        "S4_relabelings": len(PERMS),
        "equivariance_checks": eq_checks,
        "unlabeled_token_marked_orbits": len(orbit_reps),
        "full_update_bijective": True,
        "label_relabeling_equivariant": True,
        "macro_contact_birth_events": births,
        "macro_contact_death_events": deaths,
        "inactive_events": inactive,
        "graph_only_boundaries": len(graph_to_next_graphs),
        "graph_only_open_boundaries": open_graph_boundaries,
        "max_distinct_next_graphs_when_token_forgotten": max_next_graphs,
        "claim": (
            "A reversible local contact-birth rule can be formulated so that "
            "temporary vertex names are pure gauge. A relational moving token "
            "plus present contact/provenance structure gives a closed bijective "
            "dynamics; quotienting by every node relabeling leaves a well-defined "
            "unlabeled dynamics. Forgetting the token generally destroys closure."
        ),
        "remaining_gap": (
            "The underlying vertex carriers, primitive P-support contacts and "
            "token law are still assumed. This removes global node naming from "
            "the physics but does not yet generate participants themselves."
        ),
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
