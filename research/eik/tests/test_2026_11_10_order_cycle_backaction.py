"""Finite counterexample: read-order cycles, fixed faults, and backaction.

Run: python3 -m unittest -v test_2026_11_10_order_cycle_backaction.py
Only standard library; no physical sensor is simulated beyond the declared bits.
"""
import itertools
import unittest

DEVICES = (0, 1, 2)
ORDERS = tuple(itertools.permutations(DEVICES))
CYCLIC = ((0, 1, 2), (1, 2, 0), (2, 0, 1))


def backaction(order, disturbing_device, initial_bit):
    """All devices report honestly; state flips immediately AFTER d is read."""
    pos = {device: order.index(device) for device in DEVICES}
    return tuple(initial_bit ^ int(pos[i] > pos[disturbing_device]) for i in DEVICES)


def fixed_fault_compatible(reports):
    """One fixed possibly faulty device, with independent fault activation and q per epoch."""
    for d in DEVICES:
        for q in itertools.product((0, 1), repeat=len(reports)):
            for active in itertools.product((0, 1), repeat=len(reports)):
                if all(all(reports[t][i] == (q[t] ^ int(bool(active[t]) and i == d))
                           for i in DEVICES) for t in range(len(reports))):
                    return True
    return False


def arbitrary_drift_witness(order, reports):
    """No device backaction or fault; unconstrained external state changes between reads."""
    states_at_reads = tuple(reports[i] for i in order)
    flips_between_reads = sum(a != b for a, b in zip(states_at_reads, states_at_reads[1:]))
    return states_at_reads, flips_between_reads


def distinguished_devices(orders):
    return tuple(d for d in DEVICES if not fixed_fault_compatible(
        [backaction(order, d, 0) for order in orders]))


class OrderCycleBackactionTests(unittest.TestCase):
    def test_six_distinct_orders(self):
        self.assertEqual(len(ORDERS), 6)

    def test_each_single_order_looks_like_one_fixed_fault(self):
        for order, d, q in itertools.product(ORDERS, DEVICES, (0, 1)):
            self.assertTrue(fixed_fault_compatible([backaction(order, d, q)]))

    def test_repeated_identical_order_cannot_falsify_fixed_fault(self):
        for order, d, q1, q2 in itertools.product(ORDERS, DEVICES, (0, 1), (0, 1)):
            self.assertTrue(fixed_fault_compatible([backaction(order, d, q1),
                                                    backaction(order, d, q2)]))

    def test_two_order_exhaustive_count(self):
        total = 0
        falsifications = 0
        for o1, o2, d, q1, q2 in itertools.product(ORDERS, ORDERS, DEVICES, (0, 1), (0, 1)):
            total += 1
            falsifications += not fixed_fault_compatible(
                [backaction(o1, d, q1), backaction(o2, d, q2)])
        self.assertEqual((total, falsifications), (432, 120))

    def test_best_two_order_pair_identifies_at_most_two_devices(self):
        counts = [len(distinguished_devices(pair)) for pair in itertools.product(ORDERS, repeat=2)]
        self.assertEqual((max(counts), counts.count(2), counts.count(1), counts.count(0)),
                         (2, 6, 18, 12))

    def test_three_cyclic_orders_identify_all_disturbing_devices(self):
        self.assertEqual(distinguished_devices(CYCLIC), DEVICES)
        for d, bits in itertools.product(DEVICES, itertools.product((0, 1), repeat=3)):
            reports = [backaction(order, d, bit) for order, bit in zip(CYCLIC, bits)]
            self.assertFalse(fixed_fault_compatible(reports))

    def test_only_two_three_order_sets_are_universal(self):
        all_sets = tuple(itertools.combinations(ORDERS, 3))
        universal = [triple for triple in all_sets if distinguished_devices(triple) == DEVICES]
        self.assertEqual(len(all_sets), 20)
        self.assertEqual(len(universal), 2)
        self.assertIn(CYCLIC, universal)

    def test_losing_one_epoch_loses_universal_identification(self):
        for missing in range(3):
            remaining = tuple(order for t, order in enumerate(CYCLIC) if t != missing)
            self.assertEqual(len(distinguished_devices(remaining)), 1)

    def test_sham_control_is_unanimous(self):
        for order, bit in itertools.product(ORDERS, (0, 1)):
            report = tuple(bit for _ in DEVICES)
            self.assertTrue(fixed_fault_compatible([report]))
            self.assertEqual(arbitrary_drift_witness(order, report)[1], 0)

    def test_arbitrary_drift_reproduces_every_backaction_trace(self):
        for order, d, bit in itertools.product(ORDERS, DEVICES, (0, 1)):
            report = backaction(order, d, bit)
            read_states, changes = arbitrary_drift_witness(order, report)
            self.assertEqual(tuple(read_states[order.index(i)] for i in DEVICES), report)
            self.assertLessEqual(changes, 1)

    def test_cyclic_counterexample_needs_only_two_external_flips(self):
        for d in DEVICES:
            reports = [backaction(order, d, 0) for order in CYCLIC]
            self.assertEqual(sum(arbitrary_drift_witness(order, report)[1]
                                 for order, report in zip(CYCLIC, reports)), 2)

    def test_real_fixed_fault_remains_compatible_under_cyclic_orders(self):
        for d, bits, active in itertools.product(
                DEVICES, itertools.product((0, 1), repeat=3),
                itertools.product((0, 1), repeat=3)):
            reports = [tuple(bits[t] ^ int(bool(active[t]) and i == d)
                             for i in DEVICES) for t in range(3)]
            self.assertTrue(fixed_fault_compatible(reports))


if __name__ == '__main__':
    unittest.main()
