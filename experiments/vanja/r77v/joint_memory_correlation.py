"""R77V: equilibrium bit autocorrelation of the *existing* joint source-clock
reversible recorder (PR #144), not a new path-memory construction.

No external physical reader is modeled. The two-time correlation and the
continuous-time parameter t are analyst-defined probes. All rates are chosen
REP assumptions; no natural constants, time unit, or P0->law GEN.
"""
from fractions import Fraction as F
from math import exp, hypot, log2
import unittest

from experiments.gaia.joint_source_clock_counter_2026_11_12 import (
    small_edges, probability_m1,
)

STATES = tuple((k, c, m) for k in range(2) for c in range(2)
               for m in range(2))


def spin(s):
    return 1 if s[2] == 0 else -1


def apply_generator(q, f):
    return {
        x: sum((r * (f[y] - f[x]) for y, r in q[x].items()), F(0))
        for x in STATES
    }


def exact_derivatives(a, b, order=5):
    """C^(n)(0) = E_pi[Z Q^n Z] with pi=1/8 (exact fractions)."""
    if not isinstance(order, int) or isinstance(order, bool) or not 0 <= order <= 12:
        raise ValueError("invalid derivative order")
    q = small_edges(k_rate=a, clock_rate=b)
    z = {s: F(spin(s)) for s in STATES}
    f = z.copy()
    out = []
    for _ in range(order + 1):
        out.append(sum((z[s] * f[s] for s in STATES), F(0)) / 8)
        f = apply_generator(q, f)
    return tuple(out)


def closed_correlation(a, b, t):
    """Exact analytic form evaluated in floats, stable at large positive t."""
    a, b, t = float(a), float(b), float(t)
    if a < 0 or b <= 0 or t < 0:
        raise ValueError("invalid rate or time")
    w = hypot(a, b)
    return 0.5 * (
        (1 + a / w) * exp((-(a + b) + w) * t)
        + (1 - a / w) * exp((-(a + b) - w) * t)
    )


def uniformized_correlation(q, t, terms=220):
    """Independent finite CTMC matrix exponential via uniformization."""
    if t < 0 or terms < 1:
        raise ValueError("invalid probe")
    total = {s: sum(q[s].values()) for s in STATES}
    if len(set(total.values())) != 1:
        raise ValueError("requires constant exit rate")
    rate = float(next(iter(total.values())))
    if rate == 0:
        return 1.0
    z = {s: float(spin(s)) for s in STATES}
    f = z.copy()
    weight = exp(-rate * t)
    value = 0.0
    for n in range(terms):
        value += weight * sum(z[s] * f[s] for s in STATES) / 8
        f = {
            s: sum(float(r) * f[y] for y, r in q[s].items()) / rate
            for s in STATES
        }
        weight *= rate * t / (n + 1)
    if weight > 1e-12:
        raise RuntimeError("Poisson tail not adequately truncated")
    return value


def slow_decay_rate(a, b):
    """Smallest nonzero spectral decay for a,b>0 in this 8-state lift."""
    a, b = float(a), float(b)
    if a <= 0 or b <= 0:
        raise ValueError("irreducibility requires positive rates")
    return a + b - hypot(a, b)


def bit_mutual_information(correlation):
    """I(M_0;M_t) in bits under uniform equilibrium, ideal two-time readout."""
    c = float(correlation)
    if not -1 <= c <= 1:
        raise ValueError("invalid correlation")
    p = (1 + c) / 2
    if p in (0, 1):
        return 1.0
    return 1 + p * log2(p) + (1 - p) * log2(1 - p)


class R77VCorrelationTests(unittest.TestCase):
    def test_uses_prior_exact_joint_contact_and_stationarity(self):
        for a, b in ((1, 1), (2, 1), (F(1, 2), F(3, 2))):
            q = small_edges(k_rate=a, clock_rate=b)
            self.assertEqual(set(q), set(STATES))
            for x in STATES:
                for y, rate in q[x].items():
                    self.assertEqual(rate, q[y][x])
            self.assertEqual(sum(F(1, 8) for _ in STATES), F(1))

    def test_third_derivative_first_sees_source_rate(self):
        for a, b in ((F(1), F(1)), (F(2), F(1)),
                     (F(1, 2), F(3, 2))):
            d = exact_derivatives(a, b, 5)
            self.assertEqual(d[0], 1)
            self.assertEqual(d[1], -b)
            self.assertEqual(d[2], 2 * b * b)
            self.assertEqual(d[3], -2 * a * b * b - 4 * b**3)
            for n in range(4):
                self.assertEqual(d[n+2],
                                 -2*(a+b)*d[n+1] - 2*a*b*d[n])
        d1 = exact_derivatives(1, 1, 3)
        d2 = exact_derivatives(2, 1, 3)
        self.assertEqual(d1[:3], d2[:3])
        self.assertEqual(d2[3] - d1[3], -2)

    def test_ratio_is_dimensionless_conditional_identifier(self):
        for a, b in ((F(1), F(1)), (F(2), F(1)),
                     (F(1, 2), F(3, 2))):
            d = exact_derivatives(a, b, 3)
            self.assertEqual((d[3] / d[1]**3 - 4) / 2, a / b)

    def test_closed_form_matches_independent_uniformization(self):
        for a, b in ((1, 1), (2, 1), (F(1, 2), F(3, 2)), (0, 1)):
            q = small_edges(k_rate=a, clock_rate=b)
            for t in (0, 0.1, 0.5, 1, 2):
                self.assertAlmostEqual(closed_correlation(a, b, t),
                                       uniformized_correlation(q, t), places=12)

    def test_rate_change_visible_at_finite_time(self):
        self.assertAlmostEqual(closed_correlation(1, 1, 1),
                               0.47996420397057366, places=12)
        self.assertAlmostEqual(closed_correlation(2, 1, 1),
                               0.4415224942071071, places=12)
        self.assertGreater(closed_correlation(1, 1, 1),
                           closed_correlation(2, 1, 1))

    def test_positive_rates_erase_equilibrium_bit_correlation(self):
        for a, b in ((1, 1), (2, 1)):
            self.assertGreater(slow_decay_rate(a, b), 0)
            values = [closed_correlation(a, b, t)
                      for t in (0, 0.5, 1, 4, 80)]
            self.assertTrue(all(x > y > 0
                                for x, y in zip(values, values[1:])))
            ratio = closed_correlation(a, b, 90) / closed_correlation(a, b, 80)
            self.assertAlmostEqual(ratio, exp(-10*slow_decay_rate(a, b)),
                                   places=12)

    def test_no_source_motion_is_nonergodic_boundary(self):
        for t in (0, 0.5, 1, 10):
            self.assertAlmostEqual(closed_correlation(0, 1, t),
                                   (1 + exp(-2*t))/2, places=12)
        self.assertGreater(closed_correlation(0, 1, 80), 0.49)

    def test_ideal_mutual_information_is_not_free_physical_readout(self):
        self.assertAlmostEqual(bit_mutual_information(1), 1)
        self.assertAlmostEqual(bit_mutual_information(0), 0)
        a = bit_mutual_information(closed_correlation(1, 1, 1))
        b = bit_mutual_information(closed_correlation(2, 1, 1))
        self.assertAlmostEqual(a, 0.1732266203599162, places=12)
        self.assertAlmostEqual(b, 0.14558851662260563, places=12)
        self.assertGreater(a, b)

    def test_common_rate_scale_is_unidentifiable_without_clock_unit(self):
        for t in (0.1, 1, 3):
            self.assertAlmostEqual(closed_correlation(1, 2, t),
                                   closed_correlation(5, 10, t/5), places=12)

    def test_prior_event_indexed_result_is_not_reclaimed(self):
        self.assertEqual(probability_m1(1), F(1, 3))
        self.assertEqual(probability_m1(3), F(4, 9))

    def test_source_blind_counter_has_no_source_rate_signature(self):
        for a in (F(1, 2), F(1), F(2)):
            q = small_edges(k_rate=a, clock_rate=1, contextual=False)
            for t in (0.1, 1, 2):
                self.assertAlmostEqual(uniformized_correlation(q, t),
                                       exp(-2*t), places=12)

    def test_invalid_inputs(self):
        for args in ((-1, 1, 1), (1, 0, 1), (1, 1, -1)):
            with self.assertRaises(ValueError):
                closed_correlation(*args)
        with self.assertRaises(ValueError):
            exact_derivatives(1, 1, -1)
        with self.assertRaises(ValueError):
            slow_decay_rate(0, 1)
        with self.assertRaises(ValueError):
            bit_mutual_information(1.1)


if __name__ == "__main__":
    unittest.main(verbosity=2)
