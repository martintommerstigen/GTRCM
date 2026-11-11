#!/usr/bin/env python3
"""C29: independent finite checks of earlier Kaja and Andreas models.

REP/DEM/NEG only. No nature measurement, Core execution, or physical
baseline certificate. The journal head below is a synthetic constant.
"""
from collections import deque
from itertools import product
import unittest


def successors(state):
    x, gate, shadow, fuel = state
    for i in range(3):
        if ((x >> i) & 1) != ((x >> (i + 1)) & 1):
            yield (x ^ (1 << i) ^ (1 << (i + 1)), gate, shadow, fuel)
    if (x & 5) == 5 and gate == shadow == 0:
        yield (x, 1, 1, fuel)
    if gate == fuel == 1 and (x & 8) == 0:
        yield (x | 8, gate, shadow, 0)


def reachable(start):
    visited = {start}
    pending = deque([start])
    while pending:
        for after in successors(pending.popleft()):
            if after not in visited:
                visited.add(after)
                pending.append(after)
    return visited


def observed(q, columns, fault_mask, channels=3):
    value = ((1 << channels) - 1) if q else 0
    for j, column in enumerate(columns):
        if (fault_mask >> j) & 1:
            value ^= column
    return value


def passive_support(columns, channels=3):
    return {observed(q, columns, f, channels)
            for q in (0, 1) for f in range(1 << len(columns))}


class HistoricalSourceCrossCheck(unittest.TestCase):
    def test_kaja_18_oct_immediate_probe_vs_transitive_reachability(self):
        pre, trained, spent = (5, 0, 0, 1), (5, 1, 1, 1), (13, 1, 1, 0)
        sets = [reachable(s) for s in (pre, trained, spent)]
        self.assertEqual([len(s) for s in sets], [16, 10, 4])
        self.assertTrue(sets[2] < sets[1] < sets[0])
        self.assertNotIn(spent, set(successors(pre)))
        self.assertIn(spent, set(successors(trained)))
        for state in product(range(16), range(2), range(2), range(2)):
            for after in successors(state):
                self.assertEqual(state[0].bit_count() + state[3],
                                 after[0].bit_count() + after[3])

    def test_andreas_g30_passive_support_alias(self):
        model_c, model_d = (0b000, 0b001), (0b000, 0b110)
        self.assertEqual(passive_support(model_c), passive_support(model_d))
        self.assertEqual(passive_support(model_c), {0, 1, 6, 7})

    def test_named_intervention_with_stable_q_distinguishes(self):
        model_c, model_d = (0b000, 0b001), (0b000, 0b110)
        baseline = observed(0, model_c, 0)
        self.assertEqual(baseline, observed(0, model_d, 0))
        self.assertEqual(baseline ^ observed(0, model_c, 0b10), 0b001)
        self.assertEqual(baseline ^ observed(0, model_d, 0b10), 0b110)

    def test_same_synthetic_journal_head_does_not_certify_physical_q(self):
        # External q changes are not journaled in this synthetic example.
        # This is NOT a RustWorld live test.
        head_before = head_after = 'a' * 64
        model_c, model_d = (0b000, 0b001), (0b000, 0b110)
        baseline = observed(0, model_c, 0)
        c_after = observed(1, model_c, 0b10)  # physical q flipped
        d_after = observed(0, model_d, 0b10)  # physical q stable
        self.assertEqual((head_before, baseline, c_after),
                         (head_after, baseline, d_after))
        self.assertEqual(c_after, 0b110)

    def test_andreas_g29_all_channel_fault_vs_true_q_flip(self):
        for channels in range(2, 6):
            full = (1 << channels) - 1
            for q in (0, 1):
                self.assertEqual(observed(q, (full,), 1, channels),
                                 observed(q ^ 1, (full,), 0, channels))


if __name__ == '__main__':
    unittest.main(verbosity=2)
