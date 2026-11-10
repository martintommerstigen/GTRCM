"""Vanja R21: exact, model-bounded graded-audit identifiability controls.

Not an empirical experiment or a microevent derivation. Standard-library only.
"""
from fractions import Fraction as F
import unittest

VISIBLE = (F(3, 5), F(2, 5), F(2, 5))
VISIBLE_TOTAL = sum(VISIBLE)
BASE = F(3, 2)
DELTA = F(1, 2)
EPSILON = F(1, 10)
TESTED_STRENGTHS = (F(1, 10), F(1, 5), F(1, 2), F(1))
ENERGY_PER_EVENT = F(2)


def positive_part(x):
    return max(F(0), x)


def rate(world, strength, epsilon=EPSILON):
    """World B has a continuous, audit-sensitive source; A is invariant."""
    strength = F(strength)
    epsilon = F(epsilon)
    if epsilon <= 0:
        raise ValueError("epsilon must be positive")
    if strength < 0:
        raise ValueError("strength must be nonnegative")
    if world == 'A':
        return BASE
    if world == 'B':
        return BASE + DELTA * positive_part(1 - strength / epsilon)
    raise ValueError("unknown world")


def hidden_rate(world, strength):
    return rate(world, strength) - VISIBLE_TOTAL


def observable_signature(world, strength, audited):
    """Sufficient intensity signature for the stipulated independent marked Poisson law.

    E1=2*(N10+N01+N11), E2=2*E1 are deterministic from visible counts.
    If audited, the source witness also records N00 perfectly in that regime.
    """
    return (VISIBLE, (ENERGY_PER_EVENT, 2 * ENERGY_PER_EVENT),
            hidden_rate(world, strength) if audited else None)


def bounded_baseline_interval(audited_rate, minimum_strength, lipschitz):
    """Only valid if the L bound is independently established in the same regime."""
    d = F(minimum_strength) * F(lipschitz)
    return (max(VISIBLE_TOTAL, F(audited_rate) - d), F(audited_rate) + d)


class R21ExactTests(unittest.TestCase):
    def test_visible_intensity(self):
        self.assertEqual(VISIBLE_TOTAL, F(7, 5))

    def test_baseline_sources_differ(self):
        self.assertEqual((rate('A', 0), rate('B', 0)), (F(3, 2), F(2)))

    def test_hidden_source_intensities_differ(self):
        self.assertEqual((hidden_rate('A', 0), hidden_rate('B', 0)),
                         (F(1, 10), F(3, 5)))

    def test_same_complete_baseline_observable_signature(self):
        self.assertEqual(observable_signature('A', 0, False),
                         observable_signature('B', 0, False))

    def test_all_tested_positive_audits_have_same_full_signature(self):
        for s in TESTED_STRENGTHS:
            with self.subTest(s=s):
                self.assertEqual(observable_signature('A', s, True),
                                 observable_signature('B', s, True))
                self.assertEqual(rate('B', s), BASE)

    def test_unmeasured_intermediate_audit_breaks_alias(self):
        s = EPSILON / 2
        self.assertEqual(rate('B', s), F(7, 4))
        self.assertNotEqual(observable_signature('A', s, True),
                            observable_signature('B', s, True))

    def test_baseline_energy_of_all_costed_events_breaks_alias(self):
        self.assertEqual(ENERGY_PER_EVENT * rate('A', 0), F(3))
        self.assertEqual(ENERGY_PER_EVENT * rate('B', 0), F(4))

    def test_downstream_energy_of_visible_events_does_not_break_alias(self):
        self.assertEqual(ENERGY_PER_EVENT * VISIBLE_TOTAL, F(14, 5))
        self.assertEqual(observable_signature('A', 0, False)[1],
                         observable_signature('B', 0, False)[1])

    def test_continuity_at_zero_is_not_a_finite_sample_certificate(self):
        self.assertEqual(rate('B', 0), F(2))
        for n in (10, 100, 1000):
            s = EPSILON / n
            self.assertEqual(rate('B', s), F(2) - DELTA / n)
        self.assertEqual(rate('B', EPSILON), BASE)

    def test_exact_slope_required_by_piecewise_linear_counterexample(self):
        self.assertEqual(DELTA / EPSILON, F(5))
        self.assertEqual((rate('B', 0) - rate('B', EPSILON)) / EPSILON, F(5))

    def test_lipschitz_four_excludes_b_baseline(self):
        lo, hi = bounded_baseline_interval(BASE, EPSILON, 4)
        self.assertEqual((lo, hi), (F(7, 5), F(19, 10)))
        self.assertTrue(lo <= BASE <= hi)
        self.assertFalse(lo <= F(2) <= hi)

    def test_lipschitz_five_does_not_exclude_b(self):
        lo, hi = bounded_baseline_interval(BASE, EPSILON, 5)
        self.assertEqual((lo, hi), (F(7, 5), F(2)))
        self.assertTrue(lo <= F(2) <= hi)

    def test_source_lower_bound_from_visible_events(self):
        for w in ('A', 'B'):
            for s in (F(0),) + TESTED_STRENGTHS + (EPSILON / 2,):
                self.assertGreaterEqual(rate(w, s), VISIBLE_TOTAL)

    def test_audit_not_equivalent_to_baseline(self):
        self.assertNotEqual(rate('B', 0), rate('B', EPSILON))
        self.assertEqual(rate('A', 0), rate('A', EPSILON))

    def test_arbitrary_finite_positive_strength_schedule_has_alias(self):
        for schedule in ((F(1, 100),), (F(1, 1000), F(1, 10)),
                         (F(2, 7), F(3, 7), F(4, 7))):
            epsilon = min(schedule)
            self.assertEqual(rate('B', 0, epsilon), F(2))
            for s in schedule:
                self.assertEqual(rate('B', s, epsilon), BASE)

    def test_monotonicity_alone_does_not_remove_alias(self):
        grid = tuple(EPSILON * F(k, 10) for k in range(11))
        b_rates = tuple(rate('B', s) for s in grid)
        self.assertTrue(all(x >= y for x, y in zip(b_rates, b_rates[1:])))
        self.assertEqual(b_rates[0], F(2))
        self.assertEqual(b_rates[-1], BASE)

    def test_no_negative_strength(self):
        with self.assertRaises(ValueError):
            rate('B', -1)

    def test_unknown_model_is_rejected(self):
        with self.assertRaises(ValueError):
            rate('C', 0)


if __name__ == '__main__':
    unittest.main()
