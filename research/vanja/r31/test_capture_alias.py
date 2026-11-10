"""Source-conditioned capture alias in Truls K4 clock competition.

This is an exact rational audit of a *chosen* recording model, not a
new physical law or a rerun of Truls' 64-state generator.
"""
from fractions import Fraction as F
from math import comb
import unittest


def source_first(eta):
    eta = F(eta)
    if eta < 0:
        raise ValueError('eta must be nonnegative')
    return F(4, 1) / (9 + 10 * eta)


def captured_law(p, source_retention, clock_retention):
    """Return (capture fraction, source fraction among captured trials)."""
    p, a, b = map(F, (p, source_retention, clock_retention))
    if not (0 <= p <= 1 and 0 <= a <= 1 and 0 <= b <= 1):
        raise ValueError('probabilities must be in [0,1]')
    capture = p * a + (1 - p) * b
    if capture == 0:
        raise ValueError('no recorded outcomes')
    return capture, p * a / capture


def binomial_prob(n, k, q):
    return comb(n, k) * q**k * (1-q)**(n-k)


class CaptureAliasTests(unittest.TestCase):
    def test_original_truls_values(self):
        self.assertEqual(source_first(0), F(4, 9))
        self.assertEqual(source_first(1), F(4, 19))

    def test_exact_conditional_alias(self):
        a = captured_law(source_first(0), F(1, 3), 1)
        b = captured_law(source_first(1), 1, 1)
        self.assertEqual(a[1], b[1])
        self.assertEqual(a[1], F(4, 19))
        self.assertEqual(a[0], F(19, 27))
        self.assertEqual(b[0], F(1, 1))

    def test_all_captured_label_counts_match_up_to_twelve(self):
        q0 = captured_law(source_first(0), F(1, 3), 1)[1]
        q1 = captured_law(source_first(1), 1, 1)[1]
        for n in range(13):
            for k in range(n + 1):
                self.assertEqual(binomial_prob(n, k, q0), binomial_prob(n, k, q1))

    def test_equal_capture_rates_do_not_change_source_fraction(self):
        for eta in (0, F(1, 2), 1, 2):
            p = source_first(eta)
            self.assertEqual(captured_law(p, F(2, 3), F(2, 3))[1], p)

    def test_full_capture_distinguishes(self):
        self.assertNotEqual(source_first(0), source_first(1))

    def test_invalid_capture_is_rejected(self):
        with self.assertRaises(ValueError):
            captured_law(source_first(0), 0, 0)
        with self.assertRaises(ValueError):
            captured_law(source_first(0), 2, 1)


if __name__ == '__main__':
    unittest.main()
