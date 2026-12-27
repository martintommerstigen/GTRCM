"""Portable regressions. No local history or host required."""
import json
import unittest

from revisit import OFFSETS, DIRS, SIZE, pairs, fit
from history_choice import History, stream, refine
from choose_probe import search, evidence
from verify_contact import classify, candidates, design, update
from return_loop import Q


def model():
    return History((-12, 12), [0 if off != (0, 0) else 5*(a or b)
                               for off in OFFSETS for a, b in DIRS])


def event(kind, g, v=0):
    return dict(kind=kind, x=19, z=10, dx=1, dz=0, changed=True,
                generation=g, texture=[None, v, None], value=999)


class TestRevisit(unittest.TestCase):
    def test_one_effect(self):
        tr = [(0, 3*(a or b), [8*i+d]) for i in range(25)
              for d, (a, b) in enumerate(DIRS) for _ in range(3) if i == 2]
        m = refine(tr, (-10, 10))[0]
        self.assertEqual(sum(x != 0 for x in m.effects), 8)
        self.assertEqual(m.effects[2*8+7], 3)

    def test_censoring(self):
        tr = [(0, 5, [3])]*3+[(11, 12, [3])]*5
        self.assertEqual(fit(tr, legacy=True)[2][3], 0)
        m, edits, _, _ = refine(tr, (-12, 12))
        self.assertEqual(edits, [(3, 1, 5)])
        self.assertEqual(m.effects[3], 5)

    def test_no_invented_zero(self):
        f = OFFSETS.index((0, 0))*8 + DIRS.index((1, 0))
        m = refine([(0, 5, [f])]*3, (-12, 12))[0]
        m = History.restore(json.loads(json.dumps(m.state())))
        m.look(Q, 0)
        m.press(Q, (-1, 0))
        self.assertIsNone(m.look(Q, 0))
        m.press(Q, (1, 0))
        self.assertEqual(m.look(Q, 5), 5)
        self.assertIsNone(search(m, 0)[0])
        single = refine([(0, 5, [f])], (-12, 12))[0]
        self.assertIn(f, single.unknown)
        self.assertFalse(any(single.effects))

    def test_generation(self):
        rows = [event('look', 0), event('press', 1), event('look', 1, 5)]
        self.assertEqual(stream(model(), rows, lambda x: True), [0])
        rows[-1]['generation'] += 1
        self.assertEqual(stream(model(), rows, lambda x: True), [])
        samples, _, counts = pairs(rows, lambda x: True)
        self.assertEqual((samples, counts['gap']), ([], 1))

    def test_missing(self):
        m = model()
        m.look(Q, 4)
        m.press(Q, (1, 0))
        self.assertIsNone(m.look(Q, None, True))
        self.assertIsNone(m.look(Q, 5, True))
        self.assertEqual(m.distinct, 0)

    def test_hidden(self):
        m = model()
        m.look(Q, 0)
        m.press(Q, (1, 0))
        self.assertNotEqual(m.look(Q, 0), 0)
        m.press(Q, (1, 0))
        m.gap()
        self.assertIsNone(m.look(Q, 0))

    def test_restart_and_later_update(self):
        m = model()
        m.look(Q, 12)
        m.press(Q, (1, 0))
        b = History.restore(json.loads(json.dumps(m.state())))
        for obj in (m, b):
            obj.press(Q, (-1, 0))
            self.assertEqual(obj.look(Q, 7, True), 12)
            self.assertEqual(obj.margin, 5)
        self.assertEqual(m.state(), b.state())

    def test_history_reversal(self):
        m = model()
        for actual in (7, 12, 12):
            m.gap()
            m.look(Q, 12)
            for d in (1, -1):
                m.press(Q, (d, 0))
            m.look(Q, actual, True)
        self.assertEqual(m.margin, -5)

    def test_search(self):
        m = model()
        self.assertIsNone(search(m, 0, 3)[0])
        self.assertEqual(len(search(m, 0)[0][0]), 4)
        self.assertIsNone(design(History((-12, 12), [0]*SIZE), 0))

    def test_false_conclusion_and_correction(self):
        self.assertLess(evidence([(-10, -7), (-10, -10)], [-7, -7]), 0)
        m = model()
        ys = candidates(m, 0, design(m, 0))
        self.assertEqual(update(m, ys, [2]*4), 'constant')
        self.assertEqual(m.margin, 0)
        self.assertIsNone(update(m, ys, [None]*4))
        self.assertEqual(m.distinct, 0)
        self.assertEqual(update(m, ys, ys['step']), 'step')
        self.assertEqual(m.margin, 1)
        self.assertEqual(update(m, ys, ys['end']), 'end')
        self.assertEqual(m.margin, 0)

    def test_single_error(self):
        m = model()
        ys = candidates(m, 0, design(m, 0))
        for k, v in ys.items():
            obs = [x+4 for x in v]
            self.assertEqual(classify(ys, obs), k)
            for i in range(len(v)):
                bad = obs.copy()
                bad[i] -= 3
                self.assertIsNone(classify(ys, bad))


if __name__ == '__main__':
    unittest.main()
