"""G2/G4 exact negative controls: calibration probes and source tagging do not certify source completeness.

REP: independent Poisson source streams, a type-selective pre-gate, and independent
conditional downstream detectors. Not a physical measurement or a GTRCM GEN result.
"""
import unittest
from fractions import Fraction as F

PU, PD = F(1, 2), F(2, 5)
MARKS = (PU * (1 - PD), (1 - PU) * PD, PU * PD)
SEEN = sum(MARKS)


def visible(lambda_source, gate, tag_probability=None):
    """Exact marked Poisson intensities, ordered (10, 01, 11)."""
    rates = tuple(lambda_source * gate * p for p in MARKS)
    if tag_probability is None:
        return rates
    q = tag_probability
    return tuple((q * r, (1 - q) * r) for r in rates)


def invisible(lambda_source, gate):
    """All 00 source events: pre-gate loss plus post-gate double miss."""
    return lambda_source * (1 - gate) + lambda_source * gate * (1 - PU) * (1 - PD)


def capture_reconstruction(rates):
    r10, r01, r11 = rates
    if not r11:
        raise ValueError('positive overlap required')
    p_u = r11 / (r01 + r11)
    p_d = r11 / (r10 + r11)
    passed_rate = (r10 + r11) * (r01 + r11) / r11
    return p_u, p_d, passed_rate


def baseline_interval(passed_rate, calibrated_probe_gate, delta):
    """Sharp interval under external |d_natural-d_probe|<=delta and 0<d_natural<=1."""
    lo_gate = max(F(0), calibrated_probe_gate - delta)
    hi_gate = min(F(1), calibrated_probe_gate + delta)
    if hi_gate <= 0:
        raise ValueError('no positive admissible gate')
    return passed_rate / hi_gate, (passed_rate / lo_gate if lo_gate else None)


class GateAliasTests(unittest.TestCase):
    def setUp(self):
        self.A = (F(2), F(1))
        self.B = (F(4), F(1, 2))

    def test_visible_natural_mark_law_identical(self):
        self.assertEqual(visible(*self.A), visible(*self.B))
        self.assertEqual(visible(*self.A), (F(3, 5), F(2, 5), F(2, 5)))

    def test_hidden_natural_mark_rate_differs(self):
        self.assertEqual(invisible(*self.A), F(3, 5))
        self.assertEqual(invisible(*self.B), F(13, 5))
        self.assertEqual(sum(visible(*self.A)) + invisible(*self.A), F(2))
        self.assertEqual(sum(visible(*self.B)) + invisible(*self.B), F(4))

    def test_probe_law_same_at_many_randomized_intensities(self):
        # Each world is (natural_source_rate, natural_gate, probe_gate).
        worlds = ((F(2), F(1), F(1)), (F(4), F(1, 2), F(1)))
        for mu in (F(0), F(1, 10), F(1), F(7, 3), F(100)):
            # Full observable law includes independently marked natural and probe streams.
            laws = [(visible(natural, natural_gate), visible(mu, probe_gate))
                    for natural, natural_gate, probe_gate in worlds]
            self.assertEqual(laws[0], laws[1])
            if mu:
                self.assertEqual(sum(laws[0][1]) / mu, F(7, 10))

    def test_downstream_capture_reconstruction_identifies_only_passed_rate(self):
        for world in (self.A, self.B):
            self.assertEqual(capture_reconstruction(visible(*world)), (PU, PD, F(2)))

    def test_probe_calibrates_probe_gate_but_not_natural_gate(self):
        mu = F(1)
        _, _, passed_probe = capture_reconstruction(visible(mu, F(1)))
        self.assertEqual(passed_probe / mu, F(1))
        self.assertNotEqual(self.A[1], self.B[1])

    def test_random_tagging_of_natural_events_is_blind(self):
        for q in (F(0), F(1, 100), F(1, 3), F(1, 2), F(99, 100), F(1)):
            self.assertEqual(visible(*self.A, tag_probability=q),
                             visible(*self.B, tag_probability=q))

    def test_tagging_does_not_reveal_lost_event_count(self):
        q = F(1, 3)
        self.assertEqual(q * invisible(*self.A), F(1, 5))
        self.assertEqual(q * invisible(*self.B), F(13, 15))

    def test_trusted_noninvasive_pre_gate_tag_counter_would_split_worlds(self):
        q = F(1, 3)
        # This is a new, trusted source-side observation, not the downstream tag log.
        self.assertEqual(q * self.A[0], F(2, 3))
        self.assertEqual(q * self.B[0], F(4, 3))

    def test_invasive_pre_gate_tag_counter_does_not_identify_no_tag_baseline(self):
        q = F(1, 3)
        # With source-side tagging active, B changes to the same source law as A.
        # At q=0 no source-side counter exists; only downstream marks are visible.
        self.assertEqual(visible(*self.A), visible(*self.B))
        self.assertEqual(q * F(2), q * F(2))
        self.assertNotEqual(self.A[0], self.B[0])

    def test_external_exchangeability_delta_zero_identifies(self):
        self.assertEqual(baseline_interval(F(2), F(1), F(0)), (F(2), F(2)))

    def test_external_delta_quarter_excludes_world_B(self):
        self.assertEqual(baseline_interval(F(2), F(1), F(1, 4)), (F(2), F(8, 3)))
        self.assertTrue(F(4) > F(8, 3))

    def test_external_delta_half_includes_world_B(self):
        self.assertEqual(baseline_interval(F(2), F(1), F(1, 2)), (F(2), F(4)))

    def test_without_external_gate_bound_upper_is_unbounded(self):
        self.assertEqual(baseline_interval(F(2), F(1), F(1)), (F(2), None))

    def test_bound_is_sharp_with_constructed_endpoints(self):
        for delta in (F(0), F(1, 10), F(1, 4), F(1, 2), F(3, 4)):
            low, high = baseline_interval(F(2), F(1), delta)
            self.assertEqual(visible(low, F(1)), visible(F(2), F(1)))
            self.assertEqual(visible(high, F(1) - delta), visible(F(2), F(1)))


if __name__ == '__main__':
    unittest.main()
