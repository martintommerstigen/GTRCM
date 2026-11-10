"""Exhaustive three-comparator device-vs-port fault support with a physical swap.

This is a small conditional model, not a physical sensor experiment.
"""
import unittest
from itertools import product

PORTS = range(3)
REPORTS = tuple(product((0, 1), repeat=3))
IDENTITY = (0, 1, 2)  # device -> physical port
SWAP01 = (1, 0, 2)
CYCLE = (1, 2, 0)


def possible_report(y, q, bad_port, active):
    """All ports share one q during the epoch; at most one port can invert it."""
    return all(bit == (q ^ int(active and p == bad_port))
               for p, bit in enumerate(y))


def compatible(history, permutations, support_kind):
    """One fixed faulty device OR one fixed faulty port; fault can be inactive."""
    assert support_kind in ("device", "port")
    assert len(history) == len(permutations)
    return any(
        all(any(possible_report(y, q,
                                permutation[fixed] if support_kind == "device" else fixed,
                                active)
                for q, active in product((0, 1), repeat=2))
            for y, permutation in zip(history, permutations))
        for fixed in PORTS
    )


def counts(permutations):
    result = {"both": 0, "device_only": 0, "port_only": 0, "neither": 0}
    for h in product(REPORTS, repeat=len(permutations)):
        d = compatible(h, permutations, "device")
        p = compatible(h, permutations, "port")
        result[("both" if d and p else "device_only" if d else
                "port_only" if p else "neither")] += 1
    return result


def honest_sequential_reads(initial_q, flip_before_each_read):
    """All devices honest; the common physical bit can flip during an epoch."""
    q = initial_q
    readings = []
    for flip in flip_before_each_read:
        q ^= flip
        readings.append(q)
    return tuple(readings)


def minority_port(y):
    if y[0] == y[1] == y[2]:
        return None
    majority = int(sum(y) >= 2)
    return next(p for p, v in enumerate(y) if v != majority)


class SwapFaultIdentityTests(unittest.TestCase):
    def test_exhaustive_64_histories(self):
        self.assertEqual(sum(counts((IDENTITY, SWAP01)).values()), 64)

    def test_swap_counts(self):
        self.assertEqual(counts((IDENTITY, SWAP01)),
                         {"both": 32, "device_only": 8, "port_only": 8, "neither": 16})

    def test_no_swap_negative_control(self):
        self.assertEqual(counts((IDENTITY, IDENTITY)),
                         {"both": 40, "device_only": 0, "port_only": 0, "neither": 24})

    def test_three_cycle_control(self):
        self.assertEqual(counts((IDENTITY, CYCLE)),
                         {"both": 28, "device_only": 12, "port_only": 12, "neither": 12})

    def test_device_only_witness(self):
        h = ((1, 0, 0), (0, 1, 0))
        self.assertTrue(compatible(h, (IDENTITY, SWAP01), "device"))
        self.assertFalse(compatible(h, (IDENTITY, SWAP01), "port"))

    def test_port_only_witness(self):
        h = ((1, 0, 0), (1, 0, 0))
        self.assertFalse(compatible(h, (IDENTITY, SWAP01), "device"))
        self.assertTrue(compatible(h, (IDENTITY, SWAP01), "port"))

    def test_unmoved_port_ambiguous(self):
        h = ((0, 0, 1), (1, 1, 0))
        self.assertEqual([minority_port(y) for y in h], [2, 2])
        self.assertTrue(compatible(h, (IDENTITY, SWAP01), "device"))
        self.assertTrue(compatible(h, (IDENTITY, SWAP01), "port"))

    def test_missing_epoch_ambiguous(self):
        h = ((1, 0, 0), (0, 1, 0))
        self.assertTrue(compatible(h[:1], (IDENTITY,), "device"))
        self.assertTrue(compatible(h[:1], (IDENTITY,), "port"))

    def test_between_epoch_q_change_does_not_hide_minority(self):
        for q0, q1 in product((0, 1), repeat=2):
            h = (tuple(q0 ^ int(p == 0) for p in PORTS),
                 tuple(q1 ^ int(p == 1) for p in PORTS))
            self.assertEqual([minority_port(y) for y in h], [0, 1])
            self.assertTrue(compatible(h, (IDENTITY, SWAP01), "device"))
            self.assertFalse(compatible(h, (IDENTITY, SWAP01), "port"))

    def test_sequential_honest_backaction_counterexample(self):
        # Each device honestly reads q at its own time, but q changes within
        # each epoch: no common q_t exists. Same reports as device-only witness.
        honest_q_at_read = (
            honest_sequential_reads(0, (1, 1, 0)),
            honest_sequential_reads(0, (0, 1, 1)),
        )
        self.assertEqual(honest_q_at_read, ((1, 0, 0), (0, 1, 0)))
        self.assertFalse(compatible(honest_q_at_read, (IDENTITY, SWAP01), "port"))
        self.assertTrue(compatible(honest_q_at_read, (IDENTITY, SWAP01), "device"))

    def test_swap_claim_without_physical_mapping_not_sufficient(self):
        # A ledger that merely *claims* a swap cannot establish actual mapping.
        h = ((1, 0, 0), (0, 1, 0))
        self.assertTrue(compatible(h, (IDENTITY, SWAP01), "device"))
        # Actual mapping could instead be identity and the observations could
        # reflect a moving fault support (neither single fixed device nor port).
        self.assertFalse(compatible(h, (IDENTITY, IDENTITY), "device"))

    def test_three_cycle_has_no_stationary_fault_port(self):
        for p in PORTS:
            self.assertNotEqual(IDENTITY[p], CYCLE[p])


if __name__ == '__main__':
    unittest.main(verbosity=2)
