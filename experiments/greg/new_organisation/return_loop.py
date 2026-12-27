"""Intervention using the actual Host class, always rooted in a new temp dir."""
import argparse
import importlib.util
import json
from pathlib import Path
from tempfile import TemporaryDirectory

from field import Field
from history_choice import History, educate, source

Q = (19, 10)


def load_host(path):
    spec = importlib.util.spec_from_file_location('isolated_terrain', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module.Host


def trial(host, learned, order, hidden, mode, restart=False, warmup=0, horizon=1, follow=True):
    m = History.restore(learned.state())
    m.gap()
    if mode == 'end':
        m.margin = 0
    if mode == 'uninformative':
        m.margin = m.distinct = 0
        for _ in range(20):
            m.look(Q, 0)
            m.press(Q, (1, 0))
            m.look(Q, 5, learn=True)
        assert m.distinct == 0
    f = Field(['return'], feedback=['return'])
    for _ in range(warmup):
        f.pulse()
    with TemporaryDirectory(prefix='a52-') as tmp:
        world = host(root=Path(tmp))
        ticket = 0

        def contact(k, direction=1):
            nonlocal ticket
            ticket += 1
            return world.apply(0, ticket, 1, k, *Q, direction, 0, 'probe')

        for _ in range(3):
            contact('press')
        m.look(Q, contact('look')['texture'][1])
        for index, d in enumerate(order):
            contact('press', d)
            m.press(Q, (d, 0))
            if restart and index == 0:
                state = json.loads(json.dumps([m.state(), f.state()]))
                m = History.restore(state[0])
                f = Field.from_state(state[1])
        if hidden:
            # Same external disturbance in both runs. No notification to observer.
            for d in (1, 1, -1):
                contact('press', d)
        terrain = tuple(world.height)
        view = contact('look')['texture']
        predicted = m.look(Q, view[1])
        residual = (view[1]-predicted)/max(1, abs(m.hi), abs(m.lo))
        f.receive('return', 0, 0, 0, residual)
        motor = f.pulse()
        first = motor
        path = []
        for i in range(1, horizon+1):
            direction = 1 if motor > 0 else -1
            if mode != 'disconnected':
                contact('press', direction)
                m.press(Q, (direction, 0))
            after = contact('look')['texture'][1]
            path.append((direction, after))
            if i < horizon:
                if follow:
                    estimate = m.look(Q, after)
                    scale = max(1, abs(m.hi), abs(m.lo))
                    f.receive('return', 0, i, i, (after-estimate)/scale)
                motor = f.pulse()
        world.close()
        out = dict(view=view, expected=predicted, motor=round(first, 8), after=path[0][1])
        if horizon > 1:
            out['path'] = path
        return out, terrain


def check(host, learned):
    report = {}
    for hidden, mode in [(False, 'natural'), (True, 'learned'), (True, 'end'),
                         (True, 'uninformative'), (True, 'disconnected')]:
        outputs, grids = [], []
        for order in [(1, -1), (-1, 1)]:
            r, g = trial(host, learned, order, hidden, mode)
            assert (r, g) == trial(host, learned, order, hidden, mode, restart=True)
            outputs.append(r)
            grids.append(g)
        a, b = outputs
        if hidden:
            assert grids[0] == grids[1] and a['view'] == b['view']
            assert (a['motor'] != b['motor']) == (mode in ['learned', 'disconnected'])
            assert (a['after'] != b['after']) == (mode == 'learned')
        else:
            assert a['view'] != b['view']
            assert all(r['expected'] == r['view'][1] for r in outputs)
        report[mode] = outputs
    return report


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('host_file', type=Path, help='trusted local greg_etterrom.py')
    args = parser.parse_args()
    model, _ = educate(source())
    print(json.dumps(check(load_host(args.host_file), model)))
