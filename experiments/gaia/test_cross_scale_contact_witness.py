"""Negative and positive controls for an explicitly assumed toy dynamics."""
import math
import unittest
from experiments.gaia.cross_scale_contact_witness import (
    step, run, compressed_seconds,
)


class CrossScaleContactWitnessTests(unittest.TestCase):
    def test_short_impulse_switches_later_regime(self):
        small = run(0.8)
        large = run(1.2)
        self.assertEqual(small.initial, large.initial)
        self.assertEqual(small.regime, "negative")
        self.assertEqual(large.regime, "positive")
        self.assertLess(small.after_relaxation, -0.999)
        self.assertGreater(large.after_relaxation, 0.999)

    def test_zero_pulse_is_no_switch_control(self):
        out = run(0.0)
        self.assertEqual((out.initial, out.after_pulse, out.regime),
                         (-1.0, -1.0, "negative"))

    def test_exact_separatrix_does_not_choose_a_regime(self):
        out = run(1.0)
        self.assertEqual(out.after_pulse, 0.0)
        self.assertEqual(out.after_relaxation, 0.0)
        self.assertEqual(out.regime, "unresolved")

    def test_pulse_duration_is_not_identified_by_this_toy(self):
        # Equal integrated jump produces identical result: explicit model limit.
        a = run(1.2, pulse_duration=1e-4)
        b = run(1.2, pulse_duration=0.02)
        self.assertEqual(a.after_relaxation, b.after_relaxation)

    def test_fixed_points_and_symmetry(self):
        for x in (-1.0, 0.0, 1.0):
            self.assertEqual(step(x), x)
        self.assertAlmostEqual(step(-0.2), -step(0.2))

    def test_time_compression_is_not_a_law(self):
        self.assertTrue(math.isclose(compressed_seconds(80), 0.0000005333333333))
        self.assertTrue(math.isclose(compressed_seconds(200), 0.0000013333333333))
        self.assertEqual(compressed_seconds(0), 0)

    def test_rejects_out_of_model_inputs(self):
        for kwargs in (
            {"pulse_duration": 0},
            {"pulse_duration": -1},
            {"pulse_duration": 2},
            {"initial": 2},
            {"steps": 0},
            {"steps": 10001},
        ):
            with self.subTest(kwargs=kwargs):
                with self.assertRaises(ValueError):
                    run(1.2, **kwargs)
        with self.assertRaises(ValueError):
            run(-4.0)
        with self.assertRaises(ValueError):
            step(0.2, alpha=0.5)
        with self.assertRaises(ValueError):
            compressed_seconds(-1)
        with self.assertRaises(ValueError):
            compressed_seconds(1, reference_years=0)


if __name__ == "__main__":
    unittest.main()
