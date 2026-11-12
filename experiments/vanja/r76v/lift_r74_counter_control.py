"""R76V: exact 360-state lift of R74V's actual 90-state reversible CTMC.
A tree-edge-only counter is a conserved sector label, not an event count.
"""
from fractions import Fraction as F
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
sys.path.insert(0, str(HERE.parent / 'r74v'))
from reversible_clock_counter import EdgeCounter
from reversible_flag import STATES, rates, stationary

COUNTER = EdgeCounter((1, 2, 3, 0), (2, 0, 3, 1))


def sector(c, m):
    """Invariant initial memory label G_c^{-1}(m)."""
    if c == 0:
        return m
    return COUNTER.maps[(1, 0)][m] if c == 1 else (
        COUNTER.maps[(1, 0)][COUNTER.maps[(2, 1)][m]])


def lifted_edges(variant):
    original = rates(variant)
    for i, (k, c, d, w) in enumerate(STATES):
        for m in range(4):
            edges = {}
            for j, r in original[i].items():
                cc = STATES[j][1]
                mm = m if cc == c else COUNTER.maps[(c, cc)][m]
                edges[(j, mm)] = r
            yield (i, m), edges


class R74LiftTests(unittest.TestCase):
    def test_actual_r74v_lift_has_four_conserved_sectors_and_detailed_balance(self):
        pi = stationary()
        for variant in ('A', 'B'):
            q = dict(lifted_edges(variant))
            self.assertEqual(len(q), 360)
            for (i, m), edges in q.items():
                c = STATES[i][1]
                for (j, mm), r in edges.items():
                    self.assertEqual(sector(c, m), sector(STATES[j][1], mm))
                    self.assertEqual(pi[i] * r / 4,
                                     pi[j] * q[(j, mm)][(i, m)] / 4)
            self.assertEqual({sector(STATES[i][1], m) for i, m in q},
                             {0, 1, 2, 3})

    def test_counter_does_not_separate_first_and_third_clock_hops(self):
        self.assertEqual(COUNTER.follow((0, 1)),
                         COUNTER.follow((0, 1, 0, 1)))
        self.assertEqual(COUNTER.follow((0, 1)),
                         COUNTER.follow((0, 1, 2, 1)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
