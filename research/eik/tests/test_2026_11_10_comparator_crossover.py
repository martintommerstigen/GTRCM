"""GTRCM REP/DER/NEG: two-device crossover on K4 cycle reports.

This finite model stipulates edges, comparators, and report bits. It is not a
physical sensor experiment and does not derive any primitive ontology.
"""
import itertools
import unittest

EDGES = ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))
TRIANGLES = ((0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))
EINDEX = {e: i for i, e in enumerate(EDGES)}
BITS4 = tuple(itertools.product((0, 1), repeat=4))
BITS6 = tuple(itertools.product((0, 1), repeat=6))
ZERO4 = (0,) * 4
ZERO6 = (0,) * 6


def add(a, b):
    return tuple(x ^ y for x, y in zip(a, b))


def holonomy(e):
    return tuple(e[EINDEX[(u, v)]] ^ e[EINDEX[(u, w)]] ^ e[EINDEX[(v, w)]]
                 for u, v, w in TRIANGLES)

HOL = tuple(sorted({holonomy(e) for e in BITS6}))


def paired_reports(h, bias_a, bias_b, order="AB"):
    """Both devices read each triangle; order changes but no backaction assumed."""
    assert order in ("AB", "BA")
    return (add(h, bias_a), add(h, bias_b))


def shifts(before, after):
    return add(before[0], after[0]), add(before[1], after[1])


def candidate_changes(observed_a, observed_b, max_drifting_devices):
    """Possible physical holonomy changes when device drifts are unrestricted bits."""
    candidates = set()
    for physical in HOL:
        drift_a = add(observed_a, physical)
        drift_b = add(observed_b, physical)
        if (drift_a != ZERO4) + (drift_b != ZERO4) <= max_drifting_devices:
            candidates.add(physical)
    return candidates


class ComparatorCrossover(unittest.TestCase):
    def test_cycle_image_has_eight_even_parity_reports(self):
        self.assertEqual(len(HOL), 8)
        self.assertEqual(set(HOL), {h for h in BITS4 if sum(h) % 2 == 0})

    def test_stable_offsets_recover_all_physical_changes(self):
        # All 8x8x16x16 combinations, not just one illustrative example.
        checked = 0
        for h0, delta, bias_a, bias_b in itertools.product(HOL, HOL, BITS4, BITS4):
            before = paired_reports(h0, bias_a, bias_b, "AB")
            after = paired_reports(add(h0, delta), bias_a, bias_b, "BA")
            self.assertEqual(shifts(before, after), (delta, delta))
            checked += 1
        self.assertEqual(checked, 16384)

    def test_swapping_readout_order_alone_does_not_calibrate_offsets(self):
        for h, a, b in itertools.product(HOL, BITS4, BITS4):
            self.assertEqual(paired_reports(h, a, b, "AB"),
                             paired_reports(h, a, b, "BA"))

    def test_equal_changes_identify_physical_change_if_at_most_one_device_drifts(self):
        for delta in HOL:
            self.assertEqual(candidate_changes(delta, delta, 1), {delta})

    def test_unequal_changes_leave_two_physical_explanations_with_one_drift(self):
        x = ZERO4
        y = holonomy((1, 0, 0, 0, 0, 0))
        self.assertEqual(candidate_changes(x, y, 1), {x, y})

    def test_common_mode_drift_mimics_one_physical_edge_change(self):
        delta = holonomy((1, 0, 0, 0, 0, 0))
        a, b = (1, 0, 1, 0), (0, 1, 0, 1)
        physical_before = paired_reports(ZERO4, a, b)
        physical_after = paired_reports(delta, a, b)
        drift_before = paired_reports(ZERO4, a, b)
        drift_after = paired_reports(ZERO4, add(a, delta), add(b, delta))
        self.assertEqual((physical_before, physical_after),
                         (drift_before, drift_after))
        self.assertNotEqual(delta, ZERO4)

    def test_two_unrestricted_device_drifts_leave_all_eight_physical_changes(self):
        for observed in HOL:
            self.assertEqual(candidate_changes(observed, observed, 2), set(HOL))

    def test_a_single_post_swap_device_cannot_certify_stability(self):
        delta = holonomy((1, 0, 0, 0, 0, 0))
        # A read before, B read after: observed delta may be device offset.
        world_p = (add(ZERO4, ZERO4), add(delta, ZERO4))
        world_bias = (add(ZERO4, ZERO4), add(ZERO4, delta))
        self.assertEqual(world_p, world_bias)

    def test_swap_backaction_and_spontaneous_change_have_identical_data(self):
        delta = holonomy((1, 0, 0, 0, 0, 0))
        a, b = (1, 0, 1, 0), (0, 1, 0, 1)
        before = paired_reports(ZERO4, a, b)
        # World P: spontaneous change before passive swap.
        after_spontaneous = paired_reports(delta, a, b, "BA")
        # World B: no spontaneous change; swap itself toggles physical edge.
        after_backaction = paired_reports(holonomy((1, 0, 0, 0, 0, 0)), a, b, "BA")
        self.assertEqual((before, after_spontaneous), (before, after_backaction))

    def test_sham_control_separates_a_specific_swap_triggered_backaction(self):
        delta = holonomy((1, 0, 0, 0, 0, 0))
        # Hypothesis P: spontaneous physical change under both sham and swap.
        p_sham = delta
        p_swap = delta
        # Hypothesis B: only actual swap causes physical change.
        b_sham = ZERO4
        b_swap = delta
        self.assertNotEqual((p_sham, p_swap), (b_sham, b_swap))
        self.assertEqual(p_swap, b_swap)  # without sham, indistinguishable

    def test_common_trigger_in_sham_and_swap_restores_ambiguity(self):
        delta = holonomy((1, 0, 0, 0, 0, 0))
        # If both procedures disturb the same edge, sham adds no anchor.
        spontaneous = (delta, delta)
        shared_measurement_backaction = (delta, delta)
        self.assertEqual(spontaneous, shared_measurement_backaction)

    def test_known_output_toggles_do_not_break_common_mode_gauge(self):
        delta = holonomy((1, 0, 0, 0, 0, 0))
        a, b = (1, 0, 1, 0), (0, 1, 0, 1)
        for injected in BITS4:
            # Calibrating the output path tests a response, not absolute source.
            physical = tuple(add(add(delta, bias), injected) for bias in (a, b))
            common_drift = tuple(add(add(ZERO4, add(bias, delta)), injected)
                                 for bias in (a, b))
            self.assertEqual(physical, common_drift)

    def test_trusted_absolute_reference_breaks_this_specific_ambiguity(self):
        delta = holonomy((1, 0, 0, 0, 0, 0))
        # Reference is assumed to provide the same KNOWN ZERO4 input at both epochs.
        a = (1, 0, 1, 0)
        before_ref = add(ZERO4, a)
        after_ref_stable = add(ZERO4, a)
        after_ref_drifted = add(ZERO4, add(a, delta))
        self.assertEqual(before_ref, after_ref_stable)
        self.assertNotEqual(before_ref, after_ref_drifted)


if __name__ == '__main__':
    unittest.main(verbosity=2)
