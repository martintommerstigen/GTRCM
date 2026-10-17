#!/usr/bin/env python3
"""Kaja Rolf: when does a present record alter an accessible continuation?

Finite, deterministic, controlled transducer (REP), with exact exhaustive checks.
No GTRCM ontology, consciousness, or physical temporality is generated here.
Python standard library only. Run: python3 virksom_historie.py
"""

from dataclasses import dataclass
from itertools import product
from collections import deque
from fractions import Fraction

ACTIONS = ('observe', 'unlock', 'commit', 'erase')

@dataclass(frozen=True)
class State:
    mark: int       # record stored at a different modeled location
    stage: int      # current access level, between 0 and max_level
    local: int      # present local response bit


def step(state: State, action: str, max_level: int):
    """Return new state and one visible output (None = no report)."""
    assert action in ACTIONS
    assert state.mark in (0, 1) and state.local in (0, 1)
    assert 0 <= state.stage <= max_level
    if action == 'observe':
        return state, state.local
    if action == 'unlock':
        return State(state.mark, min(max_level, state.stage + 1), state.local), None
    if action == 'commit':
        return State(state.mark, state.stage, state.mark if state.stage == max_level else state.local), None
    return State(0, state.stage, state.local), None  # erase the external record only


def execute(initial: State, word: tuple[str, ...], max_level: int):
    state = initial
    trace = []
    for action in word:
        state, emitted = step(state, action, max_level)
        trace.append(emitted)
    return tuple(trace), state


def minimum_distinguishing_word(max_level: int, allowed_actions=ACTIONS):
    """BFS on pairs of states; finds shortest *observable* intervention witness."""
    first = (State(0, 0, 0), State(1, 0, 0), ())
    queue = deque([first])
    seen = {(first[0], first[1])}
    while queue:
        left, right, word = queue.popleft()
        for action in allowed_actions:
            left2, out0 = step(left, action, max_level)
            right2, out1 = step(right, action, max_level)
            nextword = word + (action,)
            if out0 != out1:
                return nextword
            pair = (left2, right2)
            if pair not in seen:
                seen.add(pair)
                queue.append((left2, right2, nextword))
    return None


def verify_minimal_by_bruteforce(max_level: int, word: tuple[str, ...]):
    for n in range(len(word)):
        for candidate in product(ACTIONS, repeat=n):
            a, _ = execute(State(0, 0, 0), candidate, max_level)
            b, _ = execute(State(1, 0, 0), candidate, max_level)
            assert a == b, (max_level, candidate, a, b)
    x, _ = execute(State(0, 0, 0), word, max_level)
    y, _ = execute(State(1, 0, 0), word, max_level)
    assert x != y


def observationally_equivalent(initial_a: State, initial_b: State, depth: int, max_level: int, actions: tuple[str, ...]):
    for n in range(depth + 1):
        for word in product(actions, repeat=n):
            if execute(initial_a, word, max_level)[0] != execute(initial_b, word, max_level)[0]:
                return False
    return True



def valid_local_quotient(max_level: int, allowed_actions: tuple[str, ...]) -> bool:
    """A projected local-state transition rule exists only if all reachable
    full states with the same local bit agree on every next visible output
    and next projected local bit for every permitted action.
    """
    initials = (State(0,0,0),State(1,0,0))
    reachable = set(initials)
    queue = deque(initials)
    while queue:
        st = queue.popleft()
        for action in allowed_actions:
            nxt,_ = step(st,action,max_level)
            if nxt not in reachable:
                reachable.add(nxt)
                queue.append(nxt)
    by_local = {}
    for st in reachable:
        for action in allowed_actions:
            nxt,out = step(st,action,max_level)
            signature=(out,nxt.local)
            key=(st.local,action)
            if key in by_local and by_local[key]!=signature:
                return False
            by_local[key]=signature
    return True


def causal_confounding():
    """Two models observationally equal under default 'always read' policy.

    There is a fair record M (one current bit). In model A, read enables M to
    influence X; in B, X receives M regardless. Both show X=M when read=1.
    Randomizing read distinguishes them. These are toy structural equations.
    """
    table = {}
    for mode in ('read_enables', 'independent_of_read'):
        for read in (0, 1):
            joint = []
            for mark in (0, 1):
                output = (mark if read else 0) if mode == 'read_enables' else mark
                joint.append((Fraction(1, 2), mark, output))
            table[(mode, read)] = tuple(joint)
    assert table[('read_enables', 1)] == table[('independent_of_read', 1)]
    p1 = sum(weight * output for weight, mark, output in table[('read_enables', 0)])
    p2 = sum(weight * output for weight, mark, output in table[('independent_of_read', 0)])
    assert p1 == 0 and p2 == Fraction(1, 2)
    return table


def run():
    # Investigation 1-3: latent difference requires a concrete access path.
    for k in range(0, 6):
        word = minimum_distinguishing_word(k)
        assert word is not None and len(word) == k + 2, (k, word)
        assert word == ('unlock',) * k + ('commit', 'observe'), (k, word)
        if k <= 4:
            verify_minimal_by_bruteforce(k, word)

    # Investigation 4: strictly local access cannot see the record even with an arbitrary program.
    # The erase action may act on the mark, but never changes local data without commit.
    assert minimum_distinguishing_word(3, ('observe', 'unlock', 'erase')) is None

    # Investigation 5: irreversible erasure has order-dependent effects.
    k = 2
    initial_0, initial_1 = State(0, 0, 0), State(1, 0, 0)
    erased_first = ('erase', 'unlock', 'unlock', 'commit', 'observe')
    copied_first = ('unlock', 'unlock', 'commit', 'erase', 'observe')
    for candidate, differs in ((erased_first, False), (copied_first, True)):
        t0, fin0 = execute(initial_0, candidate, k)
        t1, fin1 = execute(initial_1, candidate, k)
        assert (t0 != t1) == differs
        assert fin0.mark == fin1.mark == 0
        if differs:
            assert fin0.local == 0 and fin1.local == 1
        else:
            assert fin0 == fin1

    # Investigation 6: even identical present local state and current reading differ under access.
    for n in (0, 1, 2, 8):
        assert observationally_equivalent(initial_0, initial_1, n, k, ('observe',))
    assert not observationally_equivalent(initial_0, initial_1, 4, k, ACTIONS)

    # Investigation 7: when is "local bit" a sufficient autonomous state?
    # In the restricted regime, yes. With access and commit, no: same local
    # bit has history-dependent response, so projection is not closed.
    assert valid_local_quotient(2, ('observe','unlock','erase'))
    assert not valid_local_quotient(2, ACTIONS)

    # Investigation 8: observed correlation cannot alone tell if opening was causal.
    table = causal_confounding()

    # Investigation 9: protected counterfactual equivalence vs actual action.
    # The witness is merely generable; repeated observation alone does not realize it.
    w = ('unlock', 'unlock', 'commit', 'observe')
    t0, s0 = execute(initial_0, w, k)
    t1, s1 = execute(initial_1, w, k)
    assert t0 == (None, None, None, 0) and t1 == (None, None, None, 1)

    print('PASS: exhaustive access-depth tests k=0..5; full enumeration k<=4')
    print('PASS: restricted access, erasure order, non-closed projection, confounded observation, state propagation')
    print('min distinguishing sequence by access depth:')
    for k in range(6):
        w = minimum_distinguishing_word(k)
        print(f'  k={k}: length={len(w)}; path={" > ".join(w)}')
    print('erase first: locally identical; commit first: record erased but effect survives')
    print('same observational table when read=1; different P(X=1) under do(read=0): 0 vs 1/2')


if __name__ == '__main__':
    run()
