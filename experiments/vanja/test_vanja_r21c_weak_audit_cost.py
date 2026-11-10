"""Vanja R21c: exact thinning/backaction/finite-resource audit controls (REP/DER)."""
from fractions import Fraction as F
import unittest

V = F(7, 5)
EPS = F(1, 10)


def efficiency(s):
    s = F(s)
    if not (0 < s <= 1):
        raise ValueError("positive strength at most one required")
    return s


def hidden_baseline(world):
    return F(1, 10) if world == 'A' else F(3, 5)


def hidden(world, s):
    s = F(s)
    if world == 'A':
        return F(1, 10)
    if world == 'B':
        return F(1, 10) + F(1, 2) * max(F(0), 1 - s / EPS)
    raise ValueError("unknown world")


def audit_mean(world, s, duration):
    return F(duration) * efficiency(s) * hidden(world, s)


def estimator_bias(beta, s):
    return F(beta) * F(s)


def estimator_variance(h_at_s, s, duration):
    return F(h_at_s) / (F(duration) * efficiency(s))


def fisher_information(h_at_s, s, duration):
    return F(duration) * efficiency(s) / F(h_at_s)


def fit_linear(s1, h1, s2, h2):
    s1, h1, s2, h2 = map(F, (s1, h1, s2, h2))
    if s1 == s2:
        raise ValueError("rank one")
    beta = (h2 - h1) / (s2 - s1)
    return h1 - beta * s1, beta


def risk_bound(s, duration, lipschitz, max_hidden):
    s, duration, lipschitz, max_hidden = map(F, (s, duration, lipschitz, max_hidden))
    return lipschitz ** 2 * s ** 2 + max_hidden / (duration * efficiency(s))


class R21cTests(unittest.TestCase):
    def test_efficiency_goes_to_zero(self):
        self.assertEqual((efficiency(F(1, 10)), efficiency(F(1, 100))),
                         (F(1, 10), F(1, 100)))

    def test_thinned_poisson_mean_at_measured_strength(self):
        self.assertEqual(audit_mean('A', EPS, 100), F(1))
        self.assertEqual(audit_mean('B', EPS, 100), F(1))

    def test_hidden_baselines_remain_distinct(self):
        self.assertEqual((hidden_baseline('A'), hidden_baseline('B')),
                         (F(1, 10), F(3, 5)))

    def test_half_strength_breaks_alias_in_audit_counts(self):
        self.assertEqual(audit_mean('A', EPS / 2, 100), F(1, 2))
        self.assertEqual(audit_mean('B', EPS / 2, 100), F(7, 4))

    def test_exact_linear_response_bias(self):
        self.assertEqual(estimator_bias(F(-5), EPS), F(-1, 2))

    def test_exact_poisson_thinning_variance(self):
        self.assertEqual(estimator_variance(F(1, 10), EPS, 100), F(1, 100))

    def test_information_vanishes_with_strength_at_fixed_duration(self):
        self.assertEqual(fisher_information(F(1, 10), F(1, 10), 100), F(100))
        self.assertEqual(fisher_information(F(1, 10), F(1, 100), 100), F(10))

    def test_one_strength_cannot_fit_two_linear_parameters(self):
        with self.assertRaises(ValueError):
            fit_linear(EPS, F(1, 10), EPS, F(1, 10))

    def test_two_strengths_identify_if_linearity_is_true(self):
        h0, beta = fit_linear(F(1, 10), F(3, 10), F(1, 5), F(1, 2))
        self.assertEqual((h0, beta), (F(1, 10), F(2)))

    def test_linear_extrapolation_fails_for_unmeasured_smooth_region(self):
        h0_fit, beta_fit = fit_linear(EPS, hidden('B', EPS),
                                      2 * EPS, hidden('B', 2 * EPS))
        self.assertEqual((h0_fit, beta_fit), (F(1, 10), F(0)))
        self.assertNotEqual(h0_fit, hidden_baseline('B'))

    def test_optimal_risk_bound_at_rational_strength(self):
        s, t, L, H = F(1, 10), F(1000), F(1), F(2)
        self.assertEqual(s ** 3, H / (2 * L ** 2 * t))
        self.assertEqual(risk_bound(s, t, L, H), F(3, 100))
        self.assertLess(risk_bound(s, t, L, H), risk_bound(F(1, 20), t, L, H))
        self.assertLess(risk_bound(s, t, L, H), risk_bound(F(1, 5), t, L, H))

    def test_eightfold_duration_halves_optimal_strength_and_quarters_risk(self):
        self.assertEqual(risk_bound(F(1, 20), 8000, 1, 2), F(3, 400))
        self.assertEqual(risk_bound(F(1, 20), 8000, 1, 2),
                         risk_bound(F(1, 10), 1000, 1, 2) / 4)

    def test_invalid_efficiencies_rejected(self):
        for s in (0, -1, 2):
            with self.assertRaises(ValueError):
                efficiency(s)


if __name__ == '__main__':
    unittest.main()
