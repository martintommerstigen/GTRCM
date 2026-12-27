"""A5.3. Search for a physical comparison between two candidate transitions."""
import argparse
import json
from itertools import combinations, product
from collections import defaultdict
from pathlib import Path
from tempfile import TemporaryDirectory

from history_choice import History, Trace, refine, source, pairs
from return_loop import Q, load_host
from revisit import OFFSETS, DIRS


def moves(m):
    # Equivalent under both candidates at the sampled position only.
    by_delta = {}
    for d in range(len(DIRS)):
        f = OFFSETS.index((0, 0))*8 + d
        if f not in m.unknown:
            by_delta.setdefault(m.effects[f], d)
    return sorted(by_delta.values())


def forecast(m, initial, seq):
    t = Trace(initial, initial)
    for d in seq:
        m.apply(t, OFFSETS.index((0, 0))*8+d)
    return m.bound(t.total), t.step


def search(m, initial, depth=7):
    actions = moves(m)
    counts = []
    for n in range(1, depth+1):
        groups = defaultdict(list)
        for seq in product(actions, repeat=n):
            groups[tuple(sorted(seq))].append((seq, forecast(m, initial, seq)))
        best, score, count = None, 0, 0
        for group in groups.values():
            for (p, a), (q, b) in combinations(group, 2):
                count += 1
                strength = abs((a[0]-b[0])-(a[1]-b[1]))
                if strength > score:
                    best, score = (p, q), strength
        counts.append(dict(length=n, sequences=len(actions)**n, pairs=count))
        if best is not None:
            return best, counts
    return None, counts


def perform(host, seq):
    # An independent starting terrain per branch, with no intermediate look.
    with TemporaryDirectory(prefix='a53-') as tmp:
        world = host(root=Path(tmp))
        def look(i):
            return world.apply(0, i, 1, 'look', *Q, 1, 0, 'probe')['texture'][1]
        start = look(0)
        for i, d in enumerate(seq, 1):
            world.apply(0, i, 1, 'press', *Q, *DIRS[d], 'probe')
        end = look(len(seq)+1)
        world.close()
        return start, end


def evidence(expected, observed, paired=True):
    if any(v is None for v in observed):
        return None
    a, b = observed
    x, y = expected
    if paired:
        loss = [abs((a-b)-(x[i]-y[i])) for i in (0, 1)]
    else:
        loss = [abs(a-x[i])+abs(b-y[i]) for i in (0, 1)]
    return loss[0]-loss[1]


def experiment(m, host):
    initial, _ = perform(host, ())
    pair, counts = search(m, initial)
    if pair is None:
        raise ValueError('no test')
    expected = [forecast(m, initial, seq) for seq in pair]
    runs = [perform(host, seq) for seq in pair]
    assert all(start == initial for start, _ in runs)
    actual = [end for _, end in runs]
    alternate = [x[0] for x in expected]
    assert evidence(expected, actual) > 0 and evidence(expected, alternate) < 0
    result = dict(depths=counts, actions=[[DIRS[d] for d in seq] for seq in pair],
                  expected=expected, actual=actual, alternate=alternate)
    for key, truth, sign in [('host', actual, 1), ('synthetic_end', alternate, -1)]:
        scores = []
        for shift in range(-4, 5):
            obs = [v+shift for v in truth]
            scores.append([evidence(expected, obs, paired) for paired in (False, True)])
        assert all(s[1]*sign > 0 for s in scores)
        result[key] = scores
    result['unequal_bias'] = evidence(expected, [actual[0]+actual[1]-actual[0], actual[1]])
    result['repeat'] = evidence(expected, [actual[0], actual[0]])
    result['missing'] = evidence(expected, [actual[0], None])
    assert result['missing'] is None
    return result


def fresh():
    train, limits, _ = pairs(source()[:5100], lambda x: x <= 13)
    return refine(train, limits)[0]


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('host_file', type=Path)
    args = parser.parse_args()
    print(json.dumps(experiment(fresh(), load_host(args.host_file))))
