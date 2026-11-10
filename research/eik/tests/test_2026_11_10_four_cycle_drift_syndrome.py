"""GTRCM REP/DEM/NEG: K4 cycle consistency under observation drift.

All 'edges', 'bits', and 'observers' are stipulated finite representations,
not ontological primitives or evidence of a physical measurement device.
"""
import itertools
import unittest

EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
TRIANGLES = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))
EDGE_INDEX = {e: i for i, e in enumerate(EDGES)}
BITS4 = tuple(itertools.product((0, 1), repeat=4))
BITS6 = tuple(itertools.product((0, 1), repeat=6))


def xor(*bits):
    out = 0
    for bit in bits:
        out ^= bit
    return out


def cycles(edge_bits):
    """Four triangle parities for K4, measured at a common static epoch."""
    return tuple(xor(*(edge_bits[EDGE_INDEX[(u, v)]] for u, v in
                       ((tri[0], tri[1]), (tri[0], tri[2]), (tri[1], tri[2]))))
                 for tri in TRIANGLES)


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def syndrome(reports):
    """Only nontrivial linear constraint among the four triangles."""
    return xor(*reports)


def report(edge_bits, drift):
    """Drift is a per-triangle comparator flip DURING its measurement."""
    return add(cycles(edge_bits), drift)


class FourCycleDrift(unittest.TestCase):
    def test_four_triangles_have_one_parity_constraint(self):
        self.assertTrue(all(syndrome(cycles(e)) == 0 for e in BITS6))

    def test_exactly_eight_of_sixteen_reports_have_static_explanation(self):
        possible = {cycles(e) for e in BITS6}
        self.assertEqual(len(possible), 8)
        self.assertEqual(possible, {r for r in BITS4 if syndrome(r) == 0})

    def test_each_consistent_report_has_eight_edge_explanations(self):
        counts = {r: sum(cycles(e) == r for e in BITS6) for r in BITS4}
        self.assertEqual(sorted(set(counts.values())), [0, 8])
        self.assertEqual(sum(v == 8 for v in counts.values()), 8)

    def test_half_of_drift_patterns_are_invisible_to_consistency(self):
        for physical in BITS6:
            invisible = [d for d in BITS4 if syndrome(report(physical, d)) == 0]
            self.assertEqual(len(invisible), 8)
            self.assertEqual(set(invisible), {d for d in BITS4 if syndrome(d) == 0})

    def test_one_measurement_flip_detected_but_not_causally_attributed(self):
        for physical in BITS6:
            for i in range(4):
                d = tuple(int(j == i) for j in range(4))
                self.assertEqual(syndrome(report(physical, d)), 1)

    def test_two_measurement_flips_mimic_one_physical_edge_flip(self):
        physical = (0,) * 6
        one_edge_flip = (1, 0, 0, 0, 0, 0)
        two_drift_flips = (1, 1, 0, 0)
        self.assertEqual(cycles(one_edge_flip), two_drift_flips)
        self.assertEqual(report(physical, two_drift_flips), report(one_edge_flip, (0,) * 4))

    def test_all_physical_interventions_leave_two_worlds_indistinguishable(self):
        """A known edge-toggle cannot distinguish an offset in the image of C."""
        offset = (1, 0, 0, 0, 0, 0)
        drift = cycles(offset)
        for intervention in BITS6:
            world_p = report(add(offset, intervention), (0,) * 4)
            world_d = report(intervention, drift)
            self.assertEqual(world_p, world_d)

    def test_reverse_loops_do_not_add_a_new_constraint_for_xor(self):
        for e in BITS6:
            for tri, forward in zip(TRIANGLES, cycles(e)):
                reverse_edges = ((tri[1], tri[2]), (tri[0], tri[2]), (tri[0], tri[1]))
                backward = xor(*(e[EDGE_INDEX[p]] for p in reverse_edges))
                self.assertEqual(forward, backward)

    def test_static_vertex_relabeling_preserves_every_cycle(self):
        for e in BITS6:
            for gauge in BITS4:
                relabeled = tuple(t ^ gauge[u] ^ gauge[v] for t, (u, v) in zip(e, EDGES))
                self.assertEqual(cycles(e), cycles(relabeled))

    def test_calibrated_direct_edge_readout_breaks_specific_ambiguity(self):
        offset = (1, 0, 0, 0, 0, 0)
        self.assertEqual(report(offset, (0,) * 4), report((0,) * 6, cycles(offset)))
        self.assertNotEqual(offset[0], ((0,) * 6)[0])

    def test_even_nonzero_drift_can_be_undetectable(self):
        zero = (0,) * 6
        undetected = [d for d in BITS4 if d != (0,) * 4 and syndrome(report(zero, d)) == 0]
        self.assertEqual(len(undetected), 7)

    def test_odd_drift_syndrome_does_not_identify_which_report_failed(self):
        for i in range(4):
            d = tuple(int(i == j) for j in range(4))
            self.assertEqual(syndrome(report((0,) * 6, d)), 1)
        # All four distinct single-fault histories yield the same one-bit alarm.
        self.assertEqual(len({syndrome(report((0,) * 6, tuple(int(i == j) for j in range(4))))
                              for i in range(4)}), 1)


if __name__ == '__main__':
    unittest.main(verbosity=2)
