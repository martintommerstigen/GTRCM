#!/usr/bin/env python3
"""Egil R2 (2026-11-04): arbitrarily delayed causal distinguishability.

This is a chosen finite reversible representation, NOT a physical micro-law.
The proof of the depth bound appears in the companion research note.
Only Python standard library is used.
"""
from collections import deque
from itertools import product
import json


def apply_gate(state: int, i: int, *, broken: int | None = None) -> int:
    """C_i: b[i+1] ^= b[i] on the bit-mask state. Each gate is its own inverse."""
    if i == broken:
        return state
    return state ^ (((state >> i) & 1) << (i + 1))


def run(n: int, word: tuple[int, ...], x: int, *, broken: int | None = None) -> int:
    state = x  # all b[1],...,b[n] start zero; x initializes b[0]
    for i in word:
        state = apply_gate(state, i, broken=broken)
    return (state >> n) & 1


def bfs_shortest_witness(n: int):
    """BFS on differential state: evolution of x=1 XOR x=0."""
    initial = 1
    parents = {initial: (None, None)}
    todo = deque([initial])
    target = None
    while todo:
        s = todo.popleft()
        if (s >> n) & 1:
            target = s
            break
        for i in range(n):
            ns = apply_gate(s, i)
            if ns not in parents:
                parents[ns] = (s, i)
                todo.append(ns)
    assert target is not None
    witness = []
    while target != initial:
        target, i = parents[target]
        witness.append(i)
    witness.reverse()
    return tuple(witness), len(parents)


def exact_audit():
    rows = []
    for n in range(1, 12):
        witness, visited = bfs_shortest_witness(n)
        assert len(witness) == n, (n, witness)
        assert witness == tuple(range(n)), (n, witness)
        assert (run(n, witness, 0), run(n, witness, 1)) == (0, 1)
        assert (run(n, witness, 0, broken=n-1), run(n, witness, 1, broken=n-1)) == (0, 0)
        for cut in range(n):
            assert run(n, witness, 1, broken=cut) == 0
        for s in range(1 << (n + 1)):
            for i in range(n):
                assert apply_gate(apply_gate(s, i), i) == s
        words_checked = 0
        if n <= 6:
            for length in range(n):
                for w in product(range(n), repeat=length):
                    assert run(n, w, 0) == run(n, w, 1), (n,w)
                    assert run(n, w, 0) == run(n, w, 0, broken=n-1)
                    assert run(n, w, 1) == run(n, w, 1, broken=n-1)
                    words_checked += 1
        rows.append(dict(links=n, fine_bits=n+1, min_contact_depth=len(witness),
                         witness=list(witness), bfs_states_seen=visited,
                         exhaustive_words_checked=words_checked))

    # If y histories agree for the two preparations, a y-only deterministic
    # policy must choose the same next action. Coupling identical random seeds
    # extends the claim to randomized policies (see research note).
    for n in range(2, 12):
        for policy in ('cyclic', 'reverse'):
            words = tuple((j % n if policy=='cyclic' else n-1-(j%n)) for j in range(n-1))
            for cutoff in range(n):
                assert run(n, words[:cutoff], 0) == run(n, words[:cutoff], 1)

    return {'status':'PASS', 'audited_n':list(range(1,12)), 'result': rows,
            'interpretation': 'No uniform finite depth detects every possible reversible local causal dependence',
            'limits': 'Presupposes coordinates, local gates, two preparations, a clocked intervention order, an output port and comparison. No GEN of nature.'}


if __name__ == '__main__':
    print(json.dumps(exact_audit(), ensure_ascii=False, indent=2))
