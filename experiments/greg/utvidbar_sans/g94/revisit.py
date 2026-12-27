"""A5. Offline fit from later looks. No pressure response enters X or y."""
import argparse
from collections import Counter, defaultdict
from itertools import product
import json
from pathlib import Path
import sys

import numpy as np

OFFSETS = list(product(range(-2, 3), repeat=2))
DIRS = [d for d in product(range(-1, 2), repeat=2) if d != (0, 0)]
SIZE = len(OFFSETS) * len(DIRS)


def source():
    base = Path(__file__).resolve().parent.parent
    folder = next(base / d for d in ('virksom_omverden', 'A-20261227-virksom-omverden')
                  if (base / d / 'world_receipts.py').is_file())
    sys.path.insert(0, str(folder))
    from world_receipts import events, ROOT
    a = list(events(ROOT))[:13600]
    if len(a) != 13600:
        raise ValueError("short log")
    return a


def pairs(rows, target):
    """Experimental replay. Input already deduplicated by world_receipts.events."""
    last, pending, samples, visible = {}, defaultdict(list), [], []
    counts = Counter()
    gen = None
    for row in rows:
        k, g = row['kind'], row['generation']
        if k not in ('press', 'look', 'roll'):
            raise ValueError('kind')
        if k == 'press' and type(row['changed']) is not bool:
            raise ValueError('missing generation check')
        if gen is not None and g - gen != int(k == 'press' and row['changed']):
            last.clear()
            pending.clear()
            counts['gap'] += 1
        gen = g
        x, z, a, b = (row[t] for t in ('x', 'z', 'dx', 'dz'))
        d = DIRS.index((a, b))
        counts[k] += 1
        if k == 'press':
            for i, (u, v) in enumerate(OFFSETS):
                q = x+u, z+v
                if q in last:
                    pending[q].append(i*8+d)
        if k != 'look':
            continue
        for j, h in zip((-1, 0, 1), row['texture'], strict=True):
            q = x+j*a, z+j*b
            if not target(q[0]):
                continue
            if h is None:
                counts['missing'] += 1
                last.pop(q, None)
                pending.pop(q, None)
                continue
            if type(h) is not int or not (0 <= q[0] < 25 and 0 <= q[1] < 22):
                raise ValueError("observation")
            visible.append(h)
            if q in last:
                path = pending.pop(q, [])
                if path:
                    samples.append((last[q], h, path))
                else:
                    counts['untouched'] += 1
                    counts['unexpected'] += int(last[q] != h)
            last[q] = h
    return samples, (min(visible), max(visible)), dict(counts)


def matrix(samples):
    x = np.array([np.bincount(p, minlength=SIZE) for _, _, p in samples], float)
    first, after = np.array([(a, b) for a, b, _ in samples], float).T
    return first, after, x


def separate(x):
    t = x.reshape(-1, 25, 8)
    return np.column_stack((t.sum(2), t.sum(1)))


def fit(train, *, legacy=False):
    a, b, x = matrix(train)
    delta = b-a
    rng = np.random.default_rng(2712)
    targets = [delta]
    for _ in range(6):
        y = delta.copy()
        for n in np.unique(x.sum(1)):
            group = np.flatnonzero(x.sum(1) == n)
            y[group] = rng.permutation(delta[group])
        targets.append(y)

    def ridge(m, t):
        return np.linalg.solve(m.T @ m + .3*np.eye(m.shape[1]), m.T @ t)

    w = ridge(x, np.column_stack(targets))
    # A5.7. A missing direction must not dilute an observed effect.
    eligible = (x > 0).sum(0).reshape(25, 8) >= 3
    magnitude = np.abs(w[:, 0].reshape(25, 8))
    if legacy:
        strength = magnitude.mean(1)
    else:
        strength = (magnitude*eligible).sum(1) / np.maximum(1, eligible.sum(1))
    keep = strength > .4
    hits = defaultdict(list)
    for start, end, path in train:
        selected = [f for f in path if keep[f//8]]
        if len(selected) == 1:
            hits[selected[0]].append(end-start)
    effect = np.zeros(SIZE, dtype=int)
    for f, values in hits.items():
        effect[f] = round(float(np.median(values)))
    # For retained locations the amplitude needs isolated evidence too.
    known = eligible.ravel().copy()
    for f in range(SIZE):
        if keep[f//8] and (len(hits[f]) < 3 or not known[f]):
            known[f] = False
            if not legacy:
                effect[f] = 0
    info = dict(n=len(train), unknown=np.flatnonzero(~known).tolist(), strength=np.round(strength.reshape(5, 5), 3).tolist(),
                support=[dict(offset=OFFSETS[i], n=[len(hits[8*i+j]) for j in range(8)],
                              effect=effect[8*i:8*i+8].tolist()) for i in np.flatnonzero(keep)])
    return w, ridge(separate(x), delta), effect, info


def advance(h, path, effect, limits):
    low, high = limits
    for f in path:
        h = min(high, max(low, h+int(effect[f])))
    return h


def evaluate(test, model, limits):
    w, additive, effect, info = model
    if info["unknown"]:
        raise ValueError("dense comparison requires complete training coverage")
    a, b, x = matrix(test)
    predictions = {'last': a, 'joint': a+x @ w[:, 0],
                   'additive': a+separate(x) @ additive,
                   'end': np.clip(a+x @ effect, *limits)}
    for name, step in [('ordered', 1), ('reversed', -1)]:
        predictions[name] = np.array([advance(h, p[::step], effect, limits)
                                      for h, _, p in test])
    yoked = np.abs(a[:, None]+x @ w[:, 1:]-b[:, None])

    def scores(mask):
        if not mask.any():
            return {'n': 0}
        e = {k: round(float(np.mean(abs(v[mask]-b[mask]))), 6)
             for k, v in predictions.items()}
        controls = yoked[mask].mean(0)
        return dict(n=int(mask.sum()), **e, yoked_best=round(float(controls.min()), 6),
                    yoked_avg=round(float(controls.mean()), 6))
    order = predictions['ordered']
    return dict(all=scores(x.sum(1) > 0), changed=scores(a != b),
                multiple=scores((x @ (effect != 0)) >= 2),
                distinct=scores((order != predictions['reversed']) |
                                (order != predictions['end'])),
                errors=int(np.sum(order != b)))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--final', action='store_true')
    args = parser.parse_args()
    rows = source()
    train, limits, counts = pairs(rows[:6800], lambda x: x <= 13)
    model = fit(train)
    out = dict(training=counts, limits=limits, learned=model[-1])
    for k, i in [('dev', 6800), ('final', 10200)]:
        if k == 'final' and not args.final:
            break
        test, _, c = pairs(rows[i:i+3400], lambda x: x >= 18)
        out[k] = dict(counts=c, **evaluate(test, model, limits))
    print(json.dumps(out, allow_nan=False))


if __name__ == '__main__':
    main()
