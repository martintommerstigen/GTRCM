#!/usr/bin/env python3
"""R35 cross-source regression; tests two prior REPs, not a GTRCM natural law.

Sources: Selje clock calibration 2026-10-28 (blob 2922cda0),
Inger Lise sequential clock feedback 2026-10-26 (blob 2f841245).
No clock is generated from P0; all weights/effects are model inputs.
"""
from fractions import Fraction as F
from functools import reduce
from operator import mul
import unittest


def product(items):
    return reduce(mul, items, F(1))


def static_cycle(weights, route):
    return product(weights[a] / weights[b] for a, b in zip(route, route[1:]))


def sequential_cycle(weights, route, edge_effects):
    weights = list(weights)
    readings = []
    changed = False
    for a, b in zip(route, route[1:]):
        readings.append(weights[b] / weights[a])
        effects = edge_effects.get(frozenset((a, b)), {})
        for i, factor in effects.items():
            assert factor > 0
            if factor != 1:
                changed = True
            weights[i] *= factor
    return product(readings), changed


class ProtocolScopeRegression(unittest.TestCase):
    def test_selje_static_calibration_flat(self):
        # From Selje's 8-state exact cross-clock calibration result.
        c = [F(2), F(5, 2), F(3), F(7, 2),
             F(7, 2), F(4), F(9, 2), F(5)]
        self.assertEqual(static_cycle(c, (0, 2, 6, 4, 0)), 1)

    def test_inger_sequential_nonflat_both_orders(self):
        w = [F(1), F(2), F(6)]
        effects = {
            frozenset((0, 1)): {2: F(5, 4)},
            frozenset((1, 2)): {0: F(4, 3)},
            frozenset((0, 2)): {},
        }
        for route in ((0, 1, 2, 0), (0, 2, 1, 0)):
            with self.subTest(route=route):
                measured, changed = sequential_cycle(w, route, effects)
                self.assertTrue(changed)
                self.assertEqual(measured, F(4, 3))

    def test_zero_holonomy_does_not_imply_noninvasive(self):
        w = [F(1), F(2), F(6)]
        effects = {
            frozenset((0, 1)): {2: F(5, 4)},
            frozenset((1, 2)): {},
            frozenset((0, 2)): {},
        }
        measured, changed = sequential_cycle(w, (0, 1, 2, 0), effects)
        self.assertTrue(changed)
        self.assertEqual(measured, 1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
