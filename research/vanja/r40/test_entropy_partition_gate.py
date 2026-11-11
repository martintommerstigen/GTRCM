import math
import unittest
from entropy_partition_gate import (BEFORE, AFTER, Snapshot, adjacent_pairs,
                                    bright_statistics, one_segment_clock, run, shannon)


class SyntheticPartitionGate(unittest.TestCase):
    def test_original_pixels_identical_across_estimators(self):
        self.assertEqual(BEFORE.full, (1, 1, 1, 1, 1, 1, 1, 1))
        self.assertEqual(AFTER.full, (2, 0, 2, 0, 1, 1, 1, 1))
        self.assertEqual(sum(BEFORE.full), sum(AFTER.full))

    def test_bright_sector_statistics_fixed(self):
        self.assertEqual(bright_statistics(BEFORE)[:2], (4, 1.5))
        self.assertEqual(bright_statistics(AFTER)[:2], (4, 1.0))
        self.assertAlmostEqual(bright_statistics(BEFORE)[2], math.sqrt(1.25))
        self.assertAlmostEqual(bright_statistics(AFTER)[2], 1.0)

    def test_fine_entropy_delta(self):
        fine = one_segment_clock(BEFORE, AFTER, tuple)
        self.assertAlmostEqual(fine["entropy_before"], 3 * math.log(2))
        self.assertAlmostEqual(fine["entropy_after"], 2.5 * math.log(2))
        self.assertAlmostEqual(fine["delta_S"], -2 * math.log(2))

    def test_coarse_entropy_delta_zero(self):
        self.assertEqual(adjacent_pairs(BEFORE.full), (2, 2, 2, 2))
        self.assertEqual(adjacent_pairs(AFTER.full), (2, 2, 2, 2))
        coarse = one_segment_clock(BEFORE, AFTER, adjacent_pairs)
        self.assertAlmostEqual(coarse["delta_S"], 0.0)
        self.assertAlmostEqual(coarse["delta_tau"], 0.0)

    def test_clock_differs_without_new_physical_data(self):
        result = run()
        self.assertEqual(result["evidence_class"], "synthetic estimator counterexample")
        self.assertAlmostEqual(result["fine"]["delta_tau"], 2 * math.log(2))
        self.assertAlmostEqual(result["coarse"]["delta_tau"], 0.0)
        for key in ("n_before", "n_after", "phi_before", "phi_after", "width_before", "width_after"):
            self.assertEqual(result["fine"][key], result["coarse"][key])

    def test_no_change_control(self):
        no_change = Snapshot((1, 1, 1, 1), (1, 1, 1, 1))
        for partition in (tuple, adjacent_pairs):
            with self.assertRaisesRegex(ValueError, "monotone phi"):
                one_segment_clock(BEFORE, no_change, partition)

    def test_invalid_inputs_fail_closed(self):
        for x in ((), (0, 0), (-1, 2), (0.5, 0.5)):
            with self.assertRaises(ValueError):
                shannon(x)
        with self.assertRaises(ValueError):
            adjacent_pairs((1, 2, 3))


if __name__ == "__main__":
    unittest.main()
