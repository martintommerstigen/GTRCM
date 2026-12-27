"""A5.4. Design an additional intervention before using a negative result."""
import argparse
from collections import Counter
from itertools import combinations, product
import json
from pathlib import Path

from choose_probe import moves, search, perform, forecast, fresh, load_host
from revisit import DIRS


def candidates(m, start, programs):
    outcomes = [forecast(m, start, p) for p in programs]
    return {'end': [x for x, y in outcomes], 'step': [y for x, y in outcomes],
            'constant': [0]*len(programs)}


def distance(a, b):
    """Minimum number of unequal readings after allowing ONE constant offset."""
    return len(a)-max(Counter(x-y for x, y in zip(a, b, strict=True)).values())


def design(m, start):
    pair, _ = search(m, start)
    if pair is None:
        return None
    options = [seq for n in range(1, 5) for seq in product(moves(m), repeat=n)
               if seq not in pair]
    # Search limited to two extra trials. Do not pretend we found a solution
    # if more are required. The original pair is held fixed.
    for n in (0, 1, 2):
        good = []
        for extra in combinations(options, n):
            ys = candidates(m, start, pair+extra)
            if all(distance(a, b) >= 2 for a, b in combinations(ys.values(), 2)):
                good.append(extra)
        if good:
            return pair + min(good, key=lambda e: sum(map(len, e)))
    return None


def classify(ys, obs):
    if not obs or any(v is None for v in obs):
        return None
    matches = [k for k, v in ys.items() if len(v) == len(obs) and distance(v, obs) == 0]
    return matches[0] if len(matches) == 1 else None


def update(m, ys, obs):
    """Exactly one complete disjoint suite per call, no duplicate tracking here."""
    outcome = classify(ys, obs)
    if outcome in ('step', 'end'):
        m.distinct += 1
        m.margin += 1 if outcome == 'step' else -1
    return outcome


def verify(m, host):
    start, _ = perform(host, ())
    programs = design(m, start)
    if programs is None:
        raise ValueError('inconclusive design')
    ys = candidates(m, start, programs)
    actual = [perform(host, seq) for seq in programs]
    assert all(x == start for x, _ in actual)
    readings = [y for _, y in actual]
    totals = Counter()
    cases = {'step': readings, 'end': ys['end'], 'constant': [readings[0]]*len(programs)}
    for label, values in cases.items():
        for offset in range(-4, 5):
            obs = [v+offset for v in values]
            assert classify(ys, obs) == label
            totals['correct'] += 1
            for i in range(len(obs)):
                for amount in range(-4, 5):
                    corrupt = obs.copy()
                    corrupt[i] = obs[i]+amount if amount else None
                    assert classify(ys, corrupt) is None
                    totals['rejected' if amount else 'missing'] += 1
    assert m.distinct == 0 and m.margin == 0
    assert update(m, ys, cases['constant']) == 'constant'
    assert update(m, ys, readings[:-1]) is None
    assert m.distinct == 0 and m.margin == 0
    replay = classify(ys, readings.copy())
    assert update(m, ys, readings) == replay == 'step'
    return dict(programs=[[DIRS[d] for d in p] for p in programs],
                expected=ys, actual=readings, totals=dict(totals),
                full_replay=replay, margin=m.margin)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('host_file', type=Path)
    args = parser.parse_args()
    print(json.dumps(verify(fresh(), load_host(args.host_file))))
