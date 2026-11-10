"""Finite, reproducible GTRCM representation test: triangle gauge holonomy.

This is a model of three already individuated ports, not a derivation of them.
"""
import itertools
import unittest

NODES = (0, 1, 2)
EDGES = ((0, 1), (1, 2), (2, 0))
BITS3 = tuple(itertools.product((0, 1), repeat=3))


def relabel(edge_bits, gauge, edges=EDGES):
    """Change local binary coordinates at each endpoint."""
    return tuple(t ^ gauge[u] ^ gauge[v]
                 for t, (u, v) in zip(edge_bits, edges))


def holonomy(edge_bits):
    """Bit flip on a closed three-contact composition."""
    return edge_bits[0] ^ edge_bits[1] ^ edge_bits[2]


def transport(start, edge_bits):
    bit = start
    for t in edge_bits:
        bit ^= t
    return bit


def orbit(edge_bits, edges=EDGES):
    return {relabel(edge_bits, gauge, edges) for gauge in BITS3}


def sampled_reports_at_different_times(physical_bits, gauges):
    """Each edge is reported under a potentially DIFFERENT local coordinate map."""
    return tuple(physical_bits[k] ^ gauges[k][u] ^ gauges[k][v]
                 for k, (u, v) in enumerate(EDGES))


class ThreeObserverLoop(unittest.TestCase):
    def test_two_gauge_orbits(self):
        orbits = {frozenset(orbit(bits)) for bits in BITS3}
        self.assertEqual(len(orbits), 2)
        self.assertEqual(sorted(map(len, orbits)), [4, 4])

    def test_holonomy_invariant_under_all_static_gauges(self):
        for bits in BITS3:
            for gauge in BITS3:
                self.assertEqual(holonomy(bits), holonomy(relabel(bits, gauge)))

    def test_all_equal_holonomy_are_related_by_relabeling(self):
        for a in BITS3:
            for b in BITS3:
                self.assertEqual(b in orbit(a), holonomy(a) == holonomy(b))

    def test_no_single_edge_bit_is_gauge_invariant(self):
        for edge_index in range(3):
            self.assertTrue(any(bits[edge_index] != changed[edge_index]
                                for bits in BITS3 for changed in orbit(bits)))

    def test_open_chain_is_one_gauge_orbit(self):
        edges = EDGES[:2]
        labels = tuple(itertools.product((0, 1), repeat=2))
        self.assertEqual({frozenset(orbit(bits, edges)) for bits in labels},
                         {frozenset(labels)})

    def test_closed_loop_changes_returned_bit_exactly_when_odd(self):
        for bits in BITS3:
            for start in (0, 1):
                self.assertEqual(transport(start, bits) ^ start, holonomy(bits))

    def test_local_relabeling_preserves_start_end_comparison(self):
        for bits in BITS3:
            for gauge in BITS3:
                for start in (0, 1):
                    transformed = relabel(bits, gauge)
                    # Same local coordinate at node 0 at both ends.
                    start_prime = start ^ gauge[0]
                    self.assertEqual(transport(start_prime, transformed) ^ start_prime,
                                     transport(start, bits) ^ start)

    def test_static_all_zero_has_no_flip(self):
        self.assertEqual(holonomy((0, 0, 0)), 0)
        self.assertEqual(transport(1, (0, 0, 0)), 1)

    def test_static_odd_loop_has_flip(self):
        self.assertEqual(holonomy((0, 0, 1)), 1)
        self.assertEqual(transport(1, (0, 0, 1)), 0)

    def test_drifting_coordinates_can_fake_odd_report(self):
        physical = (0, 0, 0)
        # A's coordinate changes only for the last contact.
        gauges = ((0, 0, 0), (0, 0, 0), (1, 0, 0))
        reported = sampled_reports_at_different_times(physical, gauges)
        self.assertEqual(reported, (0, 0, 1))
        self.assertEqual(holonomy(reported), 1)
        self.assertEqual(holonomy(physical), 0)

    def test_one_common_gauge_does_not_fake_holonomy(self):
        for gauge in BITS3:
            reports = sampled_reports_at_different_times((0, 0, 0),
                                                          (gauge, gauge, gauge))
            self.assertEqual(holonomy(reports), 0)

    def test_unanchored_before_after_coordinate_can_fake_flip(self):
        # No physical effect, but A's local encoding changed from 0 to 1.
        physical_before = physical_after = 0
        encoding_before, encoding_after = 0, 1
        observed_before = physical_before ^ encoding_before
        observed_after = physical_after ^ encoding_after
        self.assertEqual(observed_before ^ observed_after, 1)
        self.assertEqual(physical_before ^ physical_after, 0)


if __name__ == '__main__':
    unittest.main(verbosity=2)
