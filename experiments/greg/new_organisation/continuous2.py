"""A6: one continuous Host, with an explicitly constructed change of actuator.
No live writes. A model proposes a test from the current observed height.
"""
import argparse
from collections import Counter
from functools import lru_cache
from itertools import product
import json
from pathlib import Path
from random import Random
from tempfile import TemporaryDirectory

from choose_probe import moves, forecast, fresh, load_host
from revisit import DIRS


@lru_cache(maxsize=1024)
def proposals(limits, amplitudes, start):
    """Candidate programs. Each hypothesis must differ from the other
    and from the unchanged reading. Only the shortest length is returned."""
    lo, hi = limits
    bound = lambda h: min(hi, max(lo, h))
    for n in range(1, 8):
        found = []
        for seq in product(range(len(amplitudes)), repeat=n):
            total, step = start, start
            for i in seq:
                total += amplitudes[i]
                step = bound(step+amplitudes[i])
            end = bound(total)
            if len({start, end, step}) == 3:
                found.append((seq, end, step))
        if found:
            best = max(abs(end-step) for _, end, step in found)
            return tuple((seq, end, step) for seq, end, step in found
                         if abs(end-step) == best)
    return ()


def choose(model, start, rng):
    ds = moves(model)
    from revisit import OFFSETS
    center = OFFSETS.index((0, 0))*8
    found = proposals((model.lo, model.hi), tuple(model.effects[center+d] for d in ds), start)
    if not found:
        return None
    seq, end, step = rng.choice(found)
    seq = tuple(ds[d] for d in seq)
    assert forecast(model, start, seq) == (end, step)
    return seq, end, step


def witness(start, end, step, actual):
    if actual is None or len({start, end, step}) != 3:
        return 0
    if actual == step:
        return 1
    if actual == end:
        return -1
    return 0


class Evidence:
    def __init__(self, local=False, cap=None):
        self.local, self.cap = local, cap
        self.global_score = 0
        self.sites = {}
        self.counts = {}

    def bound(self, value):
        return max(-self.cap, min(self.cap, value)) if self.cap else value

    def choice(self, q):
        score = self.global_score
        if self.local and self.counts.get(q, 0) >= 2:
            score = self.sites[q]
        return int(score > 0)

    def learn(self, q, start, end, step, actual):
        vote = witness(start, end, step, actual)
        if not vote:
            return False
        self.global_score = self.bound(self.global_score+vote)
        if self.local:
            self.sites[q] = self.bound(self.sites.get(q, 0)+vote)
            self.counts[q] = min(2, self.counts.get(q, 0)+1)
        return True

    def state(self):
        return dict(local=self.local, cap=self.cap, global_score=self.global_score,
                    sites=self.sites.copy(), counts=self.counts.copy())

    @classmethod
    def restore(cls, state):
        m = cls(state['local'], state['cap'])
        m.global_score = state['global_score']
        m.sites, m.counts = state['sites'].copy(), state['counts'].copy()
        return m


SITES = {'A': (5, 5), 'B': (12, 10), 'C': (19, 15)}
class Continuous:
    def __init__(self, host, folder):
        self.world = host(root=Path(folder))
        self.ticket = 0
        self.calls = 0

    def call(self, q, kind, d=(1, 0)):
        self.ticket += 1
        return self.world.apply(0, self.ticket, 1, kind, *q, *d, 'probe')

    def look(self, q):
        return self.call(q, 'look')['texture'][1]

    def act(self, q, sequence, batch=False):
        # Constructed actuator change: buffering cancels opposite requests
        # before physical contact. The learner sees requests, not hidden
        # actuator commands, in this intervention. Native Host unchanged.
        directions = [DIRS[d] for d in sequence]
        if batch:
            net = sum(a or b for a, b in directions)
            directions = [(1 if net > 0 else -1, 0)]*abs(net)
        for d in directions:
            self.call(q, 'press', d)
            self.calls += 1
        return self.look(q)


def score(seed, model, host, cap=4, changed=True, disturbance=False):
    from revision import Revision
    rng = Random(seed)
    models = {'cumulative': Evidence(), 'global': Evidence(cap=4),
              'local': Evidence(local=True, cap=cap), 'revision': Revision()}
    results = {}
    before = {}
    transitions = {}
    unknown = 0
    with TemporaryDirectory(prefix='a6-') as folder:
        room = Continuous(host, folder)
        for site, q in SITES.items():
            before[site] = room.look(q)
        for phase in range(3):
            table = {s: {name: [0, 0, 0] for name in models} for s in SITES}
            traces = {name: [] for name in models}
            for turn in range(20):
                sites = list(SITES)
                rng.shuffle(sites)
                for site in sites:
                    q = SITES[site]
                    start = before[site]
                    test = choose(model, start, rng)
                    if test is None:
                        unknown += 1
                        continue
                    seq, end, step = test
                    forecasts = {name: (end, step)[m.choice(site)] for name, m in models.items()}
                    batch = phase == 1 and site == 'B' and changed
                    actual = room.act(q, seq, batch)
                    before[site] = actual
                    truth = end if batch else step
                    if actual != truth:
                        raise AssertionError((phase, site, start, seq, truth, actual))
                    observed = actual
                    if disturbance and turn % 7 == 0:
                        # Counterfactual sensor readings, never fed as true start.
                        # Quantifies a gate failure, not actual hidden physics.
                        observed = (step if batch else end)
                    for name, m in models.items():
                        totals = table[site][name]
                        totals[0] += int(forecasts[name] != actual)
                        totals[1] += abs(forecasts[name]-actual)
                        totals[2] += 1
                        m.learn(site, start, end, step, observed)
                        if site == 'B':
                            traces[name].append(m.choice(site))
                    if turn == 9:
                        # Restore purely internal state, keep continuous world.
                        for name, m in models.items():
                            state = json.loads(json.dumps(m.state()))
                            restored = type(m).restore(state)
                            assert restored.state() == m.state()
                            models[name] = restored
            results[str(phase)] = table
            transitions[str(phase)] = traces
        calls = room.calls
        room.world.close()
    return dict(seed=seed, results=results, transitions=transitions,
                actual_presses=calls, no_probe=unknown, endpoints=before, states={k:m.state() for k,m in models.items()})


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('host_file', type=Path)
    parser.add_argument('--cap', type=int, default=4)
    parser.add_argument('--noise', action='store_true')
    parser.add_argument('--stable', action='store_true')
    args = parser.parse_args()
    model = fresh()
    host = load_host(args.host_file)
    runs = [score(k, model, host, cap=args.cap, disturbance=args.noise, changed=not args.stable) for k in range(100,105)]
    print(json.dumps(runs))


if __name__ == '__main__':
    main()
