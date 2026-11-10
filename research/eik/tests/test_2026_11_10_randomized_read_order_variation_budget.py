"""Conditional finite counterexample: temporal read-order variation budget.

No physical sensor data; all measurements and faults are synthetic.
"""
import unittest
from itertools import permutations, product
from fractions import Fraction

PORTS = (0, 1, 2)
ORDERS = tuple(permutations(PORTS))
REPORTS = tuple(product((0, 1), repeat=3))
IDENTITY = (0, 1, 2)  # device -> port
SWAP01 = (1, 0, 2)


def temporal_variation(report_by_port, read_order):
    """Minimum number of q flips between successive honest reads.

    The unknown initial q can equal the first report, so no initial flip is counted.
    """
    sequence = tuple(report_by_port[p] for p in read_order)
    return sum(a != b for a, b in zip(sequence, sequence[1:]))


def honest_with_budget(report_by_port, read_order, max_flips):
    return temporal_variation(report_by_port, read_order) <= max_flips


def one_fault_compatible(history, maps, kind):
    """Common physical q per epoch, one fixed faulty device or port, possibly inactive."""
    assert kind in ('device', 'port')
    return any(
        all(any(all(y[p] == (q ^ int(active and p == bad_port))
                    for p in PORTS)
                for q, active in product((0, 1), repeat=2))
            for y, mapping in zip(history, maps)
            for bad_port in [mapping[fixed] if kind == 'device' else fixed])
        for fixed in PORTS
    )


def rejected_order_count(report, budget=1):
    return sum(not honest_with_budget(report, order, budget) for order in ORDERS)


def rejected_order_pair_count(history, budget=1):
    return sum(any(not honest_with_budget(y, order, budget)
                   for y, order in zip(history, orders))
               for orders in product(ORDERS, repeat=len(history)))


class ReadOrderVariationBudgetTests(unittest.TestCase):
    def test_all_reports_and_orders_enumerated(self):
        self.assertEqual(len(REPORTS), 8)
        self.assertEqual(len(ORDERS), 6)
        self.assertEqual(sum(rejected_order_count(y) for y in REPORTS), 12)

    def test_unanimous_reports_never_rejected(self):
        for y in ((0, 0, 0), (1, 1, 1)):
            self.assertEqual(rejected_order_count(y), 0)

    def test_every_nonunanimous_report_has_two_rejecting_orders(self):
        for y in REPORTS:
            if len(set(y)) == 2:
                self.assertEqual(rejected_order_count(y), 2)

    def test_alternating_temporal_sequence_requires_two_flips(self):
        self.assertEqual(temporal_variation((1, 0, 0), (1, 0, 2)), 2)
        self.assertFalse(honest_with_budget((1, 0, 0), (1, 0, 2), 1))
        self.assertTrue(honest_with_budget((1, 0, 0), (1, 0, 2), 2))

    def test_one_flip_non_alternating_negative_control(self):
        self.assertEqual(temporal_variation((1, 0, 0), (0, 1, 2)), 1)
        self.assertTrue(honest_with_budget((1, 0, 0), (0, 1, 2), 1))

    def test_all_reports_can_be_mimicked_if_two_flips_allowed(self):
        for y in REPORTS:
            for order in ORDERS:
                self.assertTrue(honest_with_budget(y, order, 2))

    def test_device_only_swap_witness_still_valid(self):
        h = ((1, 0, 0), (0, 1, 0))
        self.assertTrue(one_fault_compatible(h, (IDENTITY, SWAP01), 'device'))
        self.assertFalse(one_fault_compatible(h, (IDENTITY, SWAP01), 'port'))

    def test_port_only_swap_witness_still_valid(self):
        h = ((1, 0, 0), (1, 0, 0))
        self.assertFalse(one_fault_compatible(h, (IDENTITY, SWAP01), 'device'))
        self.assertTrue(one_fault_compatible(h, (IDENTITY, SWAP01), 'port'))

    def test_two_nonunanimous_epochs_random_order_detection(self):
        h = ((1, 0, 0), (0, 1, 0))
        self.assertEqual(rejected_order_pair_count(h), 20)
        self.assertEqual(Fraction(rejected_order_pair_count(h), 36), Fraction(5, 9))

    def test_one_nonunanimous_epoch_detection(self):
        h = ((1, 0, 0), (0, 0, 0))
        self.assertEqual(rejected_order_pair_count(h), 12)
        self.assertEqual(Fraction(rejected_order_pair_count(h), 36), Fraction(1, 3))

    def test_all_two_epoch_fault_only_histories_have_two_nonunanimous_epochs(self):
        device_only = []
        port_only = []
        for h in product(REPORTS, repeat=2):
            d = one_fault_compatible(h, (IDENTITY, SWAP01), 'device')
            p = one_fault_compatible(h, (IDENTITY, SWAP01), 'port')
            if d and not p:
                device_only.append(h)
            if p and not d:
                port_only.append(h)
        self.assertEqual((len(device_only), len(port_only)), (8, 8))
        for h in device_only + port_only:
            self.assertTrue(all(len(set(y)) == 2 for y in h))
            self.assertEqual(rejected_order_pair_count(h), 20)

    def test_timestamps_without_read_order_are_insufficient(self):
        y = (1, 0, 0)
        self.assertTrue(any(honest_with_budget(y, order, 1) for order in ORDERS))
        self.assertTrue(any(not honest_with_budget(y, order, 1) for order in ORDERS))

    def test_missing_middle_read_destroys_two_flip_witness(self):
        y = (1, 0, 0)
        order = (1, 0, 2)
        observed = tuple(y[p] for p in order)
        self.assertEqual(observed, (0, 1, 0))
        self.assertEqual(observed[0], observed[2])
        self.assertEqual(temporal_variation(y, order), 2)

    def test_sham_swap_is_not_a_reference_for_hidden_q(self):
        # For either physical mapping, every binary report can be explained
        # by honest sequential q with two flips. Sham alone adds no anchor.
        for mapping in (IDENTITY, SWAP01):
            for y in REPORTS:
                for order in ORDERS:
                    self.assertTrue(honest_with_budget(y, order, 2))


if __name__ == '__main__':
    unittest.main(verbosity=2)
