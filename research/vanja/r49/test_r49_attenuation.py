"""R49: conditional two-transmission deadtime inversion and adversarial controls.
All tests are synthetic exact rational REP/DER/NEG, not natural measurements.
"""
from fractions import Fraction as F
import unittest


def response(q, source_rate, deadtime):
    assert q > 0 and source_rate > 0 and deadtime >= 0
    return q * source_rate / (1 + deadtime * q * source_rate)


def invert_two(q1, y1, q2, y2):
    """Fit y(q)=q*lambda/(1+tau*q*lambda) from two absolute q values."""
    if min(q1, q2, y1, y2) <= 0 or q1 == q2:
        raise ValueError("positive distinct transmissions and counts required")
    inverse_rate = (1 / y1 - 1 / y2) / (1 / q1 - 1 / q2)
    if inverse_rate <= 0:
        raise ValueError("not a positive source rate")
    deadtime = 1 / y1 - inverse_rate / q1
    if deadtime < 0:
        raise ValueError("not a nonnegative deadtime")
    return 1 / inverse_rate, deadtime


class ConditionalAttenuationGate(unittest.TestCase):
    def test_two_absolute_transmissions_recover_rates_and_deadtime(self):
        source_rates = {"A": (F(1, 2), F(2)), "B": (F(3, 4), F(3, 2))}
        for deadtime in (F(0), F(1, 10), F(1, 5), F(2, 5)):
            for source, rates in source_rates.items():
                for rate in rates:
                    y1 = response(F(1), rate, deadtime)
                    y2 = response(F(1, 2), rate, deadtime)
                    self.assertEqual(invert_two(F(1), y1, F(1, 2), y2), (rate, deadtime))
        self.assertEqual((source_rates["A"][1] / source_rates["A"][0]) /
                         (source_rates["B"][1] / source_rates["B"][0]), F(2))

    def test_third_transmission_is_a_falsifier_only_within_model(self):
        rate, tau = F(2), F(1, 5)
        q1, q2, q3 = F(1), F(1, 2), F(1, 4)
        fit = invert_two(q1, response(q1, rate, tau), q2, response(q2, rate, tau))
        self.assertEqual(response(q3, *fit), F(5, 11))
        self.assertNotEqual(response(q3, *fit), response(q3, rate, F(1, 10)))

    def test_absolute_transmission_gauge_survives_relative_calibration(self):
        rate, tau = F(2), F(1, 5)
        for q in (F(1), F(1, 2), F(1, 4)):
            self.assertEqual(response(q, rate, tau), response(q / 2, 2 * rate, tau))
        # q scaled by 1/2, lambda scaled by 2: absolute source rate unidentifiable.

    def test_common_unknown_transmission_scale_preserves_relative_contrast(self):
        rates = {"A": (F(1, 2), F(2)), "B": (F(3, 4), F(3, 2))}
        tau = F(1, 5)
        q1, q2 = F(1), F(1, 2)
        def inferred(source, event, physical_scale):
            rate = rates[source][event]
            y1 = response(q1 * physical_scale, rate, tau)
            y2 = response(q2 * physical_scale, rate, tau)
            return invert_two(q1, y1, q2, y2)[0]
        common = {(s, k): inferred(s, k, F(1, 2)) for s in rates for k in (0, 1)}
        contrast = (common['A', 1] / common['A', 0]) / (common['B', 1] / common['B', 0])
        self.assertEqual(contrast, F(2))
        # A source/type-specific unknown transmission breaks that cancellation.
        scales = {('A', 0): F(1, 2), ('A', 1): F(1, 3),
                  ('B', 0): F(1, 2), ('B', 1): F(1, 2)}
        mixed = {(s, k): inferred(s, k, scales[s, k]) for s in rates for k in (0, 1)}
        biased = (mixed['A', 1] / mixed['A', 0]) / (mixed['B', 1] / mixed['B', 0])
        self.assertEqual(biased, F(4, 3))

    def test_source_backaction_mimics_deadtime_even_with_three_levels(self):
        rate, tau = F(2), F(1, 5)
        transmissions = (F(1), F(1, 2), F(1, 4))
        measured = [response(q, rate, tau) for q in transmissions]
        # Competing world: linear detector, but source preparation changes with q.
        alternative_source_rates = [y / q for q, y in zip(transmissions, measured)]
        self.assertEqual(len(set(alternative_source_rates)), 3)
        for q, y, source_rate in zip(transmissions, measured, alternative_source_rates):
            self.assertEqual(response(q, source_rate, F(0)), y)
        self.assertEqual(invert_two(transmissions[0], measured[0],
                                    transmissions[1], measured[1]), (rate, tau))

    def test_nonparametric_transfer_matches_three_levels_but_not_fourth(self):
        rate, tau = F(2), F(1, 5)
        def alternative(x):
            return x / (1 + tau*x) + F(1, 100) * x * (x - 2) * (x - 1) * (x - F(1, 2))
        for q in (F(1), F(1, 2), F(1, 4)):
            self.assertEqual(alternative(q * rate), response(q, rate, tau))
        self.assertNotEqual(alternative(F(3, 4) * rate), response(F(3, 4), rate, tau))
        values = [alternative(q * rate) for q in (F(1, 4), F(1, 2), F(3, 4), F(1))]
        self.assertTrue(all(0 < a < b for a, b in zip(values, values[1:])))

    def test_reject_degenerate_or_nonphysical_inversion(self):
        with self.assertRaises(ValueError):
            invert_two(F(1), F(1), F(1), F(1))
        with self.assertRaises(ValueError):
            invert_two(F(1), F(1), F(1, 2), F(2))


if __name__ == '__main__':
    unittest.main(verbosity=2)
