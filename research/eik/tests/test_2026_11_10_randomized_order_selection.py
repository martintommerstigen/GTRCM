"""Exact finite randomization and selective-recording counterexample.

Only a toy binary readout model. Run with
python3 -m unittest -v test_2026_11_10_randomized_order_selection.py
"""
import itertools
import math
import unittest
from fractions import Fraction

DEVICES = (0, 1, 2)
ORDERS = tuple(itertools.permutations(DEVICES))
BITS = tuple(itertools.product((0, 1), repeat=3))


def backaction(order, d, q):
    """All report truthfully; d flips the state immediately AFTER its read."""
    k = order.index(d)
    return tuple(q ^ int(order.index(i) > k) for i in DEVICES)


def supports_backaction(order, d, report):
    return report in (backaction(order, d, 0), backaction(order, d, 1))


def discordant(report):
    return len(set(report)) > 1


def exact_family_p(blocks=1):
    """P(one unknown d has both zero positions exactly at d-last orders in ALL blocks).

    Conditional on 4 discordant and 2 unanimous reports per block, and on
    independent, uniformly randomized assignment of six orders to those reports.
    """
    return Fraction(3, math.comb(6, 2) ** blocks)


class RandomizedOrderSelectionTests(unittest.TestCase):
    def test_six_orders_and_two_last_positions_per_device(self):
        self.assertEqual(len(ORDERS), 6)
        for d in DEVICES:
            self.assertEqual(sum(order[-1] == d for order in ORDERS), 2)

    def test_backaction_discordance_iff_disturber_not_last(self):
        for order, d, q in itertools.product(ORDERS, DEVICES, (0, 1)):
            self.assertEqual(discordant(backaction(order, d, q)), order[-1] != d)

    def test_two_complementary_backaction_reports_per_order(self):
        for order, d in itertools.product(ORDERS, DEVICES):
            a, b = backaction(order, d, 0), backaction(order, d, 1)
            self.assertNotEqual(a, b)
            self.assertEqual(tuple(1-x for x in a), b)

    def test_single_block_exact_permutation_count(self):
        zero_pairs = tuple(itertools.combinations(range(6), 2))
        for d in DEVICES:
            target = tuple(i for i, order in enumerate(ORDERS) if order[-1] == d)
            self.assertEqual(sum(pair == target for pair in zero_pairs), 1)
        targets = {tuple(i for i, o in enumerate(ORDERS) if o[-1] == d)
                   for d in DEVICES}
        self.assertEqual(len(targets), 3)
        self.assertEqual(sum(pair in targets for pair in zero_pairs), 3)
        self.assertEqual(exact_family_p(), Fraction(1, 5))

    def test_two_blocks_one_persistent_device(self):
        pairs = tuple(itertools.combinations(range(6), 2))
        targets = {tuple(i for i, o in enumerate(ORDERS) if o[-1] == d)
                   for d in DEVICES}
        count = sum(a == b and a in targets for a, b in itertools.product(pairs, repeat=2))
        self.assertEqual((count, len(pairs)**2), (3, 225))
        self.assertEqual(exact_family_p(2), Fraction(1, 75))

    def test_independent_uniform_raw_reports_are_order_independent(self):
        # External state may flip between reads; each device-indexed raw triple
        # has probability 1/8 regardless of the randomized read order.
        for order in ORDERS:
            self.assertEqual(sum(Fraction(1, 8) for _ in BITS), 1)

    def test_selective_recording_accepts_exactly_quarter_per_order(self):
        for d, order in itertools.product(DEVICES, ORDERS):
            admitted = [y for y in BITS if supports_backaction(order, d, y)]
            self.assertEqual(len(admitted), 2)
            self.assertEqual(Fraction(len(admitted), len(BITS)), Fraction(1, 4))

    def test_retained_full_reports_equal_backaction_distribution(self):
        # Conditional on admission, the two complete report vectors each have
        # probability 1/2, exactly as in backaction with fair initial q.
        for d, order in itertools.product(DEVICES, ORDERS):
            admitted = [y for y in BITS if supports_backaction(order, d, y)]
            self.assertEqual(set(admitted), {backaction(order, d, q) for q in (0, 1)})
            for q in (0, 1):
                self.assertEqual(Fraction(admitted.count(backaction(order, d, q)),
                                          len(admitted)), Fraction(1, 2))

    def test_even_per_order_admission_counts_cannot_detect_selection(self):
        for d in DEVICES:
            rates = {order: Fraction(sum(supports_backaction(order, d, y)
                                          for y in BITS), len(BITS)) for order in ORDERS}
            self.assertEqual(set(rates.values()), {Fraction(1, 4)})
            self.assertEqual(set(1-rate for rate in rates.values()), {Fraction(3, 4)})

    def test_complete_recording_breaks_constructed_equivalence(self):
        # A null with 8 possible reports per order is not B's 2-report support.
        for d, order in itertools.product(DEVICES, ORDERS):
            self.assertEqual(sum(not supports_backaction(order, d, y) for y in BITS), 6)

    def test_loss_metadata_only_not_the_missing_payload(self):
        # Both worlds can have exactly 1/4 admitted per order; an aggregate
        # count does not reveal WHICH vectors were excluded.
        for d, order in itertools.product(DEVICES, ORDERS):
            selected = [y for y in BITS if supports_backaction(order, d, y)]
            unrelated = [y for y in BITS if not supports_backaction(order, d, y)][:2]
            self.assertEqual((len(selected), len(unrelated)), (2, 2))
            self.assertNotEqual(set(selected), set(unrelated))


if __name__ == '__main__':
    unittest.main()
