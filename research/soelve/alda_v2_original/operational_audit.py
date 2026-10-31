#!/usr/bin/env python3
"""GTRCM operational counterexample laboratory (stdlib only).

Tests whether observations distinguish interventions, and whether a coarse
observable is sufficient to predict consequences. Finite models are *probes*,
not ontological claims. No source project is modified.
"""
import argparse
import itertools
import json
from collections import defaultdict
from pathlib import Path


def partitions(n):
    """All set partitions in canonical restricted-growth notation."""
    if n == 0:
        yield ()
        return
    def rec(p):
        if len(p) == n:
            yield tuple(p)
            return
        for block in range(max(p) + 2):
            yield from rec(p + [block])
    yield from rec([0])


def deterministic_closure(f, p):
    """Closure iff observationally equal states remain equal after F."""
    for i in range(len(f)):
        for j in range(i):
            if p[i] == p[j] and p[f[i]] != p[f[j]]:
                return False, (j, i, f[j], f[i])
    return True, None


def controlled_closure(actions, p):
    """Every admissible intervention must preserve the partition."""
    for name, f in actions.items():
        ok, witness = deterministic_closure(f, p)
        if not ok:
            return False, {'action': name, 'witness': witness}
    return True, None


def shortest_distinguishing_word(actions, observation, a, b, max_depth=8):
    """BFS: shortest experiment distinguishing a,b, including empty experiment."""
    frontier = [(a, b, ())]
    seen = {(a, b)}
    while frontier:
        x, y, word = frontier.pop(0)
        if observation[x] != observation[y]:
            return word
        if len(word) >= max_depth:
            continue
        for name, f in actions.items():
            pair = (f[x], f[y])
            if pair not in seen:
                seen.add(pair)
                frontier.append((pair[0], pair[1], word + (name,)))
    return None


def counterexample():
    # Two states 0,1 appear identical to the original observer.
    # A single intervention makes them distinguishable.
    obs = (0, 0, 1, 1)
    actions = {
        'idle': (0, 1, 2, 3),
        'probe': (2, 1, 0, 3),  # permutation: swap 0<->2
    }
    word = shortest_distinguishing_word(actions, obs, 0, 1)
    assert word == ('probe',)
    return {
        'observation': obs,
        'actions': actions,
        'initially_indistinguishable': obs[0] == obs[1],
        'shortest_distinguishing_intervention': word,
        'closure_without_probe': controlled_closure({'idle': actions['idle']}, obs)[0],
        'closure_with_probe': controlled_closure(actions, obs)[0],
    }


def partition_survey():
    f = (1, 2, 3, 0)
    interventions = {'cycle': f, 'reverse': (3, 0, 1, 2), 'swap_0_1': (1, 0, 2, 3)}
    counts = defaultdict(int)
    examples = []
    for p in partitions(4):
        base, _ = deterministic_closure(f, p)
        active, witness = controlled_closure(interventions, p)
        counts['partitions'] += 1
        counts['cycle_closed'] += int(base)
        counts['all_interventions_closed'] += int(active)
        if base and not active:
            examples.append({'partition': p, 'breaking_intervention': witness})
    assert counts['partitions'] == 15  # Bell(4)
    assert counts['all_interventions_closed'] <= counts['cycle_closed']
    return {'counts': dict(counts), 'examples': examples[:5]}


def transient_without_persistence():
    # A one-shot signal has no persistence, but affects a receiver.
    events = [{'signal': s, 'receiver': r, 'signal_after': 0,
               'receiver_after': s ^ r} for s, r in itertools.product((0, 1), repeat=2)]
    assert events[0]['receiver_after'] != events[2]['receiver_after']
    return events


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--out', required=True)
    a = p.parse_args()
    data = {'intervention_counterexample': counterexample(),
            'partition_survey': partition_survey(),
            'transient_individuation': transient_without_persistence(),
            'interpretation': 'Operational equivalence depends on available interventions. Persistence is not required for a consequential event. Finite examples do not select fundamental physics.'}
    path = Path(a.out)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2))
    print(json.dumps(data['partition_survey']['counts']))
    print('PASS: operational counterexample, partition survey, transient event')


if __name__ == '__main__':
    main()
