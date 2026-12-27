"""A5.2. A fitted local transition model and an evidence-based order switch."""
from collections import defaultdict
from dataclasses import dataclass, asdict
import json
from statistics import median

from revisit import DIRS, OFFSETS, SIZE, pairs, fit, source, evaluate


@dataclass
class Trace:
    total: int
    step: int


class History:
    """Two running states per visible position. Shared evidence across positions."""
    def __init__(self, limits, effects, unknown=()):
        self.lo, self.hi = limits
        self.effects = tuple(int(x) for x in effects)
        if self.lo >= self.hi or len(self.effects) != SIZE:
            raise ValueError('shape')
        self.unknown = frozenset(unknown)
        self.margin = 0
        self.distinct = 0
        self.seen = {}

    def bound(self, v):
        return max(self.lo, min(self.hi, v))

    def apply(self, trace, f):
        if f in self.unknown:
            raise ValueError('unmeasured transition')
        amount = self.effects[f]
        trace.total += amount
        trace.step = self.bound(trace.step + amount)

    def press(self, pos, direction):
        d = DIRS.index(direction)
        for i, (dx, dz) in enumerate(OFFSETS):
            q = pos[0]+dx, pos[1]+dz
            if i*8+d in self.unknown:
                self.seen.pop(q, None)
            elif q in self.seen:
                self.apply(self.seen[q], i*8+d)

    def gap(self):
        self.seen.clear()

    def predict(self, trace):
        return trace.step if self.margin > 0 else self.bound(trace.total)

    def resolve(self, trace, actual, learn):
        prediction = self.predict(trace)
        if learn:
            end = self.bound(trace.total)
            self.distinct += int(end != trace.step)
            self.margin += abs(end-actual)-abs(trace.step-actual)
        return prediction

    def look(self, q, h, learn=False):
        previous = self.seen.pop(q, None)
        if h is None:
            return None
        self.seen[q] = Trace(h, h)
        if previous is not None:
            return self.resolve(previous, h, learn)
        return None

    def state(self):
        return dict(version=2, unknown=sorted(self.unknown), limits=[self.lo, self.hi], effects=list(self.effects),
                    margin=self.margin, distinct=self.distinct,
                    seen=[[list(q), asdict(t)] for q, t in self.seen.items()])

    @classmethod
    def restore(cls, s):
        if s['version'] != 2:
            raise ValueError('schema')
        m = cls(s['limits'], s['effects'], s['unknown'])
        m.margin, m.distinct = s['margin'], s['distinct']
        m.seen = {tuple(q): Trace(**t) for q, t in s['seen']}
        return m


def refine(train, limits):
    w, a, effects, info = fit(train)
    # Keep spatial selection even if one median rounded to zero.
    support = {OFFSETS.index(s['offset']) for s in info['support']}
    inner = defaultdict(list)
    for h, v, path in train:
        relevant = [f for f in path if f//8 in support]
        if len(relevant) == 1 and limits[0] < v < limits[1]:
            inner[relevant[0]].append(v-h)
    edits = []
    for f, samples in inner.items():
        if len(samples) >= 3:
            value = round(median(samples))
            if value != effects[f]:
                edits.append((f, int(effects[f]), value))
                effects[f] = value
    return History(limits, effects, info["unknown"]), edits, len(support), sum(len(v) >= 3 for v in inner.values())


def educate(rows):
    train, limits, counts = pairs(rows[:5100], lambda x: x <= 13)
    m, edits, support_count, eligible = refine(train, limits)
    contrasts, _, second = pairs(rows[5100:6800], lambda x: x <= 13)
    for h, v, path in contrasts:
        if m.unknown.intersection(path):
            continue
        t = Trace(h, h)
        for f in path:
            m.apply(t, f)
        m.resolve(t, v, True)
    report = dict(training=len(train), calibration=len(contrasts), limits=limits,
                  distinct=m.distinct, margin=m.margin, edits=edits, support=support_count,
                  eligible=eligible,
                  gap=counts.get('gap', 0)+second.get('gap', 0))
    return m, report


def stream(model, rows, target):
    """Frozen prediction directly from each event, independent of offline paths."""
    model.gap()
    gen = None
    results = []
    for r in rows:
        k = r['kind']
        g = r['generation']
        if gen is not None and g-gen != int(k == 'press' and r['changed']):
            model.gap()
        gen = g
        x, z, dx, dz = [r[t] for t in ('x', 'z', 'dx', 'dz')]
        if k == 'press':
            model.press((x, z), (dx, dz))
        if k == 'look':
            for j, v in zip((-1, 0, 1), r['texture'], strict=True):
                q = x+j*dx, z+j*dz
                if target(q[0]):
                    pred = model.look(q, v)
                    if pred is not None:
                        results.append(abs(pred-v))
    return results


def main():
    rows = source()
    tr, limits, n = pairs(rows[:6800], lambda x: x <= 13)
    base = fit(tr)
    model, report = educate(rows)
    matched, edits, _, _ = refine(tr, limits)
    print(json.dumps(dict(**report, matched_edits=edits, equal_effects=matched.effects == model.effects)))
    for name, block in [('dev', rows[6800:10200]), ('final', rows[10200:])]:
        test, _, counts = pairs(block, lambda x: x >= 18)
        old = evaluate(test, base, limits)
        residuals = []
        matched_errors = []
        for h, v, path in test:
            t = Trace(h, h)
            for f in path:
                model.apply(t, f)
            mt = Trace(h, h)
            for f in path:
                matched.apply(mt, f)
            matched_errors.append(abs(mt.step-v))
            residuals.append(abs(model.predict(t)-v))
        online = stream(model, block, lambda x: x >= 18)
        if len(online) != len(test)+counts.get('untouched', 0) or sum(online) != sum(residuals):
            raise ValueError('online disagreement or unaccounted change')
        print(json.dumps(dict(block=name, counts=counts, baseline=old,
                              errors=sum(e > 0 for e in residuals),
                              matched_step_error=sum(matched_errors), mae=sum(residuals)/len(residuals),
                              all_revisits=len(online), stream_error=sum(online))))


if __name__ == '__main__':
    main()
