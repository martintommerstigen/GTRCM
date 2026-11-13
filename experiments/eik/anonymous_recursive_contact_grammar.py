#!/usr/bin/env python3
r"""Eik R43 — exhaustive anonymous recursive contact grammar.

Representation
--------------
Four temporary vertex labels are coordinate gauge. A graph mask carries the
currently active undirected contacts. A relational token is a full ordering
(i,j,k,l) of the four carriers; only the first three form the active local
wedge.

Local reversible contact event
------------------------------
If contacts i-j and j-k exist, toggle contact i-k.
Then move the token by a fixed permutation sigma of its four *positions*.

The contact toggle is self-inverse because its two support edges are not the
target edge. The token move is bijective. Node names never enter the law.

Why 24 token rules?
-------------------
The 24 ordered four-tuples form a regular S4-set under relabeling of vertex
values. Within the grammar "same fixed rearrangement of token positions
everywhere", the 24 position permutations exhaust the homogeneous bijective
token moves. Each commutes with arbitrary node relabeling.

Questions tested exhaustively
-----------------------------
1. Are all 24 full dynamics bijective and S4-equivariant?
2. Can a contact born by the rule later serve as support for another birth?
3. Can a three-edge path become K4?
4. Can any rule change the connected-component partition?

Status: REP / exact DER / exhaustive DEM / NEG / OPEN.
"""

from __future__ import annotations

from itertools import combinations, permutations
from collections import Counter
import json

N = 4
V = tuple(range(N))
EDGES = tuple(combinations(V, 2))
EDGE_INDEX = {e: i for i, e in enumerate(EDGES)}
NODE_PERMS = tuple(permutations(V))
TOKEN_RULES = tuple(permutations(range(4)))
TOKENS = tuple(permutations(V))

State = tuple[int, tuple[int, int, int, int]]


def edge(a: int, b: int) -> tuple[int, int]:
    return (a, b) if a < b else (b, a)


def has(mask: int, e: tuple[int, int]) -> bool:
    return bool(mask & (1 << EDGE_INDEX[e]))


def toggle(mask: int, e: tuple[int, int]) -> int:
    return mask ^ (1 << EDGE_INDEX[e])


def move_token(token, sigma):
    return tuple(token[sigma[i]] for i in range(4))


def inverse_sigma(sigma):
    out = [0] * 4
    for i, j in enumerate(sigma):
        out[j] = i
    return tuple(out)


def step(state: State, sigma) -> State:
    mask, token = state
    i, j, k, _ = token
    if has(mask, edge(i, j)) and has(mask, edge(j, k)):
        mask = toggle(mask, edge(i, k))
    return mask, move_token(token, sigma)


def inverse_step(state: State, sigma) -> State:
    mask, token_now = state
    token_prev = move_token(token_now, inverse_sigma(sigma))
    i, j, k, _ = token_prev
    if has(mask, edge(i, j)) and has(mask, edge(j, k)):
        mask = toggle(mask, edge(i, k))
    return mask, token_prev


def relabel_mask(mask, p):
    out = 0
    for e in EDGES:
        if has(mask, e):
            re = edge(p[e[0]], p[e[1]])
            out |= 1 << EDGE_INDEX[re]
    return out


def relabel(state, p):
    mask, token = state
    return relabel_mask(mask, p), tuple(p[x] for x in token)


def components(mask):
    unseen = set(V)
    comps = []
    while unseen:
        seed = next(iter(unseen))
        stack = [seed]
        comp = set()
        while stack:
            x = stack.pop()
            if x in comp:
                continue
            comp.add(x)
            unseen.discard(x)
            for a, b in EDGES:
                if not has(mask, (a, b)):
                    continue
                if a == x and b not in comp:
                    stack.append(b)
                if b == x and a not in comp:
                    stack.append(a)
        comps.append(tuple(sorted(comp)))
    return tuple(sorted(comps))


def permutation_order(sigma):
    token0 = (0, 1, 2, 3)
    token = token0
    for n in range(1, 13):
        token = move_token(token, sigma)
        if token == token0:
            return n
    raise AssertionError("S4 element order exceeded bound")


def recursive_birth_witness(sigma):
    """Return a trajectory using a previously born active contact as support."""
    for initial_mask in range(1 << len(EDGES)):
        for initial_token in TOKENS:
            s = (initial_mask, initial_token)
            born_active = set()
            seen = set()
            while s not in seen:
                seen.add(s)
                mask, token = s
                i, j, k, _ = token
                supports = (edge(i, j), edge(j, k))
                target = edge(i, k)

                if all(has(mask, e) for e in supports):
                    if any(e in born_active for e in supports):
                        return {
                            "initial_mask": initial_mask,
                            "initial_token": initial_token,
                            "state": s,
                            "born_active_supports": tuple(sorted(born_active)),
                            "current_supports": supports,
                            "target": target,
                        }

                    before = has(mask, target)
                    s2 = step(s, sigma)
                    after = has(s2[0], target)
                    if not before and after:
                        born_active.add(target)
                    elif before and not after:
                        born_active.discard(target)
                    s = s2
                else:
                    s = step(s, sigma)
    return None


def path_mask():
    mask = 0
    for e in ((0, 1), (1, 2), (2, 3)):
        mask |= 1 << EDGE_INDEX[e]
    return mask


def path_to_k4(sigma):
    start_mask = path_mask()
    K4 = (1 << len(EDGES)) - 1
    best = None
    best_token = None

    for token in TOKENS:
        s = (start_mask, token)
        seen = set()
        n = 0
        while s not in seen:
            if s[0] == K4:
                if best is None or n < best:
                    best = n
                    best_token = token
                break
            seen.add(s)
            s = step(s, sigma)
            n += 1
    return best, best_token


def verify():
    states = tuple(
        (mask, token)
        for mask in range(1 << len(EDGES))
        for token in TOKENS
    )
    assert len(states) == 64 * 24

    summaries = []
    total_equivariance_checks = 0
    recursive_count = 0
    k4_count = 0

    for sigma in TOKEN_RULES:
        # Exact bijectivity / inverse.
        images = {step(s, sigma) for s in states}
        assert len(images) == len(states)
        assert all(inverse_step(step(s, sigma), sigma) == s for s in states)

        # Node labels are pure gauge.
        for s in states:
            for p in NODE_PERMS:
                assert step(relabel(s, p), sigma) == relabel(step(s, sigma), p)
                total_equivariance_checks += 1

        # Every local toggle preserves connected components: adding a chord
        # stays inside a component; deleting the chord leaves the two-edge path.
        for s in states:
            s2 = step(s, sigma)
            assert components(s[0]) == components(s2[0])

        witness = recursive_birth_witness(sigma)
        recursive = witness is not None
        if recursive:
            recursive_count += 1

        k4_steps, k4_token = path_to_k4(sigma)
        reaches_k4 = k4_steps is not None
        if reaches_k4:
            k4_count += 1
            assert recursive

        summaries.append({
            "sigma": list(sigma),
            "token_rule_order": permutation_order(sigma),
            "recursive_born_contact_support": recursive,
            "path_P4_reaches_K4": reaches_k4,
            "minimum_steps_P4_to_K4": k4_steps,
            "witness_initial_token": list(k4_token) if k4_token else None,
        })

    assert recursive_count == 12
    assert k4_count == 4

    by_order_recursive = Counter(
        (x["token_rule_order"], x["recursive_born_contact_support"])
        for x in summaries
    )

    result = {
        "status": "PASS",
        "token_rules_exhausted": len(TOKEN_RULES),
        "states_per_rule": len(states),
        "node_relabelings_per_state": len(NODE_PERMS),
        "total_equivariance_checks": total_equivariance_checks,
        "all_rules_bijective": True,
        "all_rules_S4_equivariant": True,
        "all_rules_preserve_connected_components": True,
        "rules_allowing_recursive_contact_support": recursive_count,
        "rules_taking_P4_path_to_K4": k4_count,
        "order_recursive_histogram": {
            f"order{o}_recursive_{str(r).lower()}": n
            for (o, r), n in sorted(by_order_recursive.items())
        },
        "rules": summaries,
        "claim": (
            "Within this complete four-carrier homogeneous token grammar, "
            "reversible anonymous local dynamics can recursively build new "
            "direct contacts: in 12/24 token laws a born contact later supports "
            "another birth, and 4/24 can take a three-edge path to K4. Yet every "
            "law preserves the connected-component partition. New direct access "
            "can emerge inside an already related component, but this grammar "
            "cannot create relation ex nihilo between disconnected components."
        ),
        "gtrcm_consequence": (
            "A macro instrument/contact network can self-enrich using relations "
            "that were already indirectly present. Breaking a true disconnected "
            "boundary requires an additional mediating relation or a broader "
            "physical substrate; merely iterating local transitive closure cannot "
            "do it."
        ),
        "not_claimed": [
            "four carriers are fundamental",
            "graph connectivity is fundamental ontology",
            "one of the 24 token rules is nature's law",
            "component preservation holds for every conceivable GTRCM rule",
        ],
    }

    print(json.dumps(result, indent=2, sort_keys=True))
    return result


if __name__ == "__main__":
    verify()
