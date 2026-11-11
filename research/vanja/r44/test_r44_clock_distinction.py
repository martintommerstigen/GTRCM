#!/usr/bin/env python3
"""R44 source-audit negative controls: Svale 28 Oct vs Vega 29 Oct.

No novel physics is claimed. Chosen finite CTMC representations, exact Fraction.
Reproduces a restricted third-tick discriminator and a full-world co-scaling
non-discriminator. Does not access natural data or a physical apparatus.
"""
from fractions import Fraction as F
import unittest

# Original source cases: Svale 2026-10-28, finite-memory and third-tick notes.
CASES = {
    'C': (F(1), F(2), F(1, 2), F(1)),
    'D': (F(13, 32), F(3, 2), F(225, 416), F(1, 2)),
}


def two_tick_joint(d, e, p, mu, k=F(1)):
    m1 = p * d * k / ((k + d) * (k + e))
    m2 = p * d * k**2 * (2*k + d + e) / ((k + d)**2 * (k + e)**2)
    f = m1 * k / (k + mu)
    s = m2
    j = m1 * k / (k + e + mu)
    return (1 - f - s + j, s - j, f - j, j)


def three_tick_all_one(d, e, p, mu, k=F(1)):
    m1 = p * d * k / ((k + d) * (k + e))
    return m1 * k / (k + e + mu) * k / (k + e + 2*mu)


def next_event_distribution(hazards):
    total = sum(hazards, F(0))
    return tuple(h / total for h in hazards)


class R44HistoricalDistinction(unittest.TestCase):
    def test_two_tick_full_joint_alias(self):
        c = two_tick_joint(*CASES['C'])
        d = two_tick_joint(*CASES['D'])
        self.assertEqual(c, d)
        self.assertEqual(c, (F(131,144), F(7,144), F(1,48), F(1,48)))
        self.assertEqual(sum(c), 1)

    def test_third_tick_breaks_specific_alias(self):
        self.assertEqual(three_tick_all_one(*CASES['C']), F(1,240))
        self.assertEqual(three_tick_all_one(*CASES['D']), F(1,168))
        self.assertNotEqual(three_tick_all_one(*CASES['C']), three_tick_all_one(*CASES['D']))

    def test_vega_full_world_common_scaling_invisible_to_event_order(self):
        # Vega's chosen prepared state: source, clock, reference, probe, loss.
        h = (F(1), F(1), F(2), F(1), F(1))
        c = F(9,2)
        self.assertEqual(next_event_distribution(h), next_event_distribution(tuple(c*x for x in h)))
        self.assertEqual(next_event_distribution(h)[2], F(1,3))

    def test_vega_fixed_reference_changes_law_class(self):
        h = (F(1), F(1), F(2), F(1), F(1))
        partial = (F(9,2), F(9,2), F(2), F(9,2), F(9,2))
        self.assertEqual(next_event_distribution(h)[2], F(1,3))
        self.assertEqual(next_event_distribution(partial)[2], F(1,10))

    def test_arbitrary_statewise_full_scaling_keeps_local_menu(self):
        h = (F(2,3), F(7,5), F(11,9))
        for c in (F(1,7), F(3,2), F(19)):
            self.assertEqual(next_event_distribution(h), next_event_distribution(tuple(c*x for x in h)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
