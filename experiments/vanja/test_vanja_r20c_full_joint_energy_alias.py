"""R20c: exact full joint law of visible marked counts and downstream energy ledgers.

Energy ledgers cover the visible branch only; the hidden source branch is
supplied by an unmetered physical energy channel. This explicitly violates
R19b's closed-total-energy premise. It is a synthetic Poisson model.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
from unittest import TestCase, main

R = (F(3, 5), F(2, 5), F(2, 5))
LAMBDA_A, LAMBDA_B = F(3, 2), F(2)
VISIBLE = sum(R)


def hidden_rate(source_rate):
    assert source_rate >= VISIBLE
    return source_rate - VISIBLE


def mark_probabilities(source_rate):
    assert source_rate >= VISIBLE
    return tuple(r/source_rate for r in R) + (1 - VISIBLE/source_rate,)


def downstream_energy_counts(n10, n01, n11):
    n_visible = n10 + n01 + n11
    return (2 * n_visible, 4 * n_visible)


def visible_joint_weight_without_common_exponential(counts, window, source_rate):
    """Formal Poisson joint mass divided by exp(-visible_rate*T).

    Since the same exponential multiplies both worlds, exact Fraction
    equality of these coefficients proves all finite count-vector laws equal.
    """
    return _weight(counts, window, source_rate)


def _weight(counts, window, source_rate):
    out = F(1)
    for rate, n in zip((source_rate*p for p in mark_probabilities(source_rate)[:3]), counts):
        out *= (rate * window)**n / factorial(n)
    return out


def observable_signature(counts, window, source_rate):
    # Source rate deliberately has no effect on downstream observation.
    assert source_rate >= VISIBLE
    return (counts, downstream_energy_counts(*counts),
            visible_joint_weight_without_common_exponential(counts, window, source_rate))


class R20cFullJointAlias(TestCase):
    def test_hidden_rates_differ(self):
        self.assertEqual(hidden_rate(LAMBDA_A), F(1, 10))
        self.assertEqual(hidden_rate(LAMBDA_B), F(3, 5))

    def test_all_125_joint_count_energy_coefficients_identical(self):
        for window in (F(1, 2), F(1), F(3)):
            for counts in product(range(5), repeat=3):
                self.assertEqual(observable_signature(counts, window, LAMBDA_A),
                                 observable_signature(counts, window, LAMBDA_B))

    def test_ledger_energy_is_exact_function_of_visible_events(self):
        for counts in product(range(4), repeat=3):
            e1, e2 = downstream_energy_counts(*counts)
            self.assertEqual(e2, 2*e1)
            self.assertEqual(e1, 2*sum(counts))

    def test_hidden_source_pgf_is_different(self):
        # Coefficient of w in the source pgf derivative at w=1 is lambda*T.
        self.assertNotEqual(LAMBDA_A * F(3), LAMBDA_B * F(3))

    def test_same_full_visible_rate(self):
        self.assertEqual(VISIBLE, F(7, 5))
        self.assertEqual(R, (F(3, 5), F(2, 5), F(2, 5)))

    def test_hidden_energy_demand_is_unmetered(self):
        # This is exactly the extra physical premise needed to distinguish
        # downstream energy from total source energy.
        self.assertEqual(2*hidden_rate(LAMBDA_A), F(1, 5))
        self.assertEqual(2*hidden_rate(LAMBDA_B), F(6, 5))

    def test_closed_total_energy_measurement_would_split(self):
        self.assertEqual(2*LAMBDA_A, F(3))
        self.assertEqual(2*LAMBDA_B, F(4))

    def test_poisson_visible_pgf_linear_coefficients_independent_of_hidden(self):
        # In log PGF, coefficient of visible mark variable for each class
        # is T*r_i, independent of the unobserved 00 rate.
        for window in (F(1, 3), F(1), F(7, 2)):
            coefficients_a = tuple(window*LAMBDA_A*p for p in mark_probabilities(LAMBDA_A)[:3])
            coefficients_b = tuple(window*LAMBDA_B*p for p in mark_probabilities(LAMBDA_B)[:3])
            self.assertEqual(coefficients_a, coefficients_b)
            self.assertEqual(coefficients_a, tuple(window*r for r in R))


if __name__ == '__main__':
    main()
