#!/usr/bin/env python3
"""Independent finite-field enumeration of Andreas G30 (4 Nov 2026).

Only finite REP/DEM/NEG. Uses a fresh span enumeration and model partitions,
not Andreas's source implementation. No nature or real sensor measurements.
"""
from collections import Counter
from itertools import product
import unittest


def support(columns, m):
    full = (1 << m) - 1
    values = {0, full}
    for col in columns:
        values |= {v ^ col for v in tuple(values)}
    return tuple(sorted(values))


def quotient_column(col, m):
    full = (1 << m) - 1
    return min(col, col ^ full)


class G30IndependentEnumeration(unittest.TestCase):
    def test_all_74924_passive_spans_against_bruteforce(self):
        count = 0
        for m in range(2, 5):
            full = (1 << m) - 1
            for k in range(1, 5):
                for cols in product(range(1 << m), repeat=k):
                    got = support(cols, m)
                    brute = set()
                    for q in (0, 1):
                        for fault in range(1 << k):
                            y = full if q else 0
                            for j, c in enumerate(cols):
                                if (fault >> j) & 1:
                                    y ^= c
                            brute.add(y)
                    self.assertEqual(got, tuple(sorted(brute)))
                    count += 1
        self.assertEqual(count, 74924)

    def test_partial_prepared_classes_match_g30(self):
        expected = {(3, 3): [(5, 336), (22, 48), (112, 8), (512, 1)],
                    (4, 3): [(16, 1344), (100, 96), (704, 8), (4096, 1)]}
        for (m, k), expected_by_p in expected.items():
            cols_list = list(product(range(1 << m), repeat=k))
            for p, (classes, largest) in enumerate(expected_by_p):
                groups = Counter((support(cols, m), cols[:p]) for cols in cols_list)
                self.assertEqual((len(groups), max(groups.values())),
                                 (classes, largest))

    def test_all_named_preparations_without_q_continuity_leave_complements(self):
        for m in range(2, 5):
            for k in range(1, 5):
                groups = Counter(tuple(quotient_column(c, m) for c in cols)
                                 for cols in product(range(1 << m), repeat=k))
                self.assertEqual(len(groups), 2 ** ((m - 1) * k))
                self.assertEqual(set(groups.values()), {2 ** k})


if __name__ == '__main__':
    unittest.main(verbosity=2)
