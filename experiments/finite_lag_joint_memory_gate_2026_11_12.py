"""Finite-lag identifiability gate for the R77V joint source-clock bit.

Conditional mathematics only: stationary ideal C(n*delta), n=0,1,2,3,
with *physically guaranteed* equal positive time gaps. No physical reader,
clock, or naturally selected rate is constructed here.
"""
import math
import unittest


def correlation(a, b, t):
    """Independent two-exponential evaluation of the unchanged R77V model."""
    if a < 0 or b <= 0 or t < 0:
        raise ValueError("invalid parameters")
    w = math.hypot(a, b)
    return (0.5 * (1 + a / w) * math.exp((w - a - b) * t)
            + 0.5 * (1 - a / w) * math.exp((-w - a - b) * t))


def infer_ratio_from_three_lags(c1, c2, c3, tolerance=1e-8):
    """Recover a/b without knowing delta, conditional on exact equal-lag R77V.

    The moment/Hankel inversion is not numerically reliable for near-zero
    spacing, very long spacing, or nearly single-exponential mixtures.
    """
    if not all(math.isfinite(v) for v in (c1, c2, c3)):
        raise ValueError("nonfinite observation")
    h = c2 - c1 * c1
    if h <= 0:
        raise ValueError("rank-deficient or inconsistent correlation")
    s = (c3 - c1 * c2) / h
    q = s * c1 - c2
    discriminant = s * s - 4 * q
    if discriminant <= 0:
        raise ValueError("not a distinct two-mode mixture")
    root = math.sqrt(discriminant)
    lam1, lam2 = (s + root) / 2, (s - root) / 2
    if not (0 < lam2 < lam1 < 1):
        raise ValueError("not an interior positive-rate R77V spectrum")
    p = (c1 - lam2) / (lam1 - lam2)
    z = 2 * p - 1
    if not (0 < z < 1):
        raise ValueError("not an interior positive-source R77V weight")
    # The R77V spectrum imposes a constraint beyond generic two exponentials.
    observed = (-math.log(lam1) - math.log(lam2)) / (math.log(lam1) - math.log(lam2))
    required = z + math.sqrt(1 - z*z)
    if abs(observed - required) > tolerance:
        raise ValueError("equal-lag R77V consistency violated")
    return z / math.sqrt(1 - z*z)


def inverse_time(a, b, value):
    """Find a time matching a target C by monotone bisection (a,b>0)."""
    if not (a > 0 and b > 0 and 0 < value < 1):
        raise ValueError("invalid inversion target")
    low, high = 0.0, 1.0
    while correlation(a, b, high) > value:
        high *= 2
    for _ in range(90):
        mid = (low + high) / 2
        if correlation(a, b, mid) > value:
            low = mid
        else:
            high = mid
    return (low + high) / 2


class FiniteLagTests(unittest.TestCase):
    def test_exact_equal_lags_identify_dimensionless_ratio(self):
        for a, b, dt in ((2, 1, .7), (1, 1, .5), (.25, 1.5, .3), (5, 2, 1.1)):
            with self.subTest(a=a, b=b, dt=dt):
                values = [correlation(a, b, n * dt) for n in (1, 2, 3)]
                self.assertAlmostEqual(infer_ratio_from_three_lags(*values), a / b, places=8)

    def test_common_rate_scale_is_unidentifiable(self):
        x = [correlation(2, 1, n * .7) for n in (1, 2, 3)]
        y = [correlation(14, 7, n * .1) for n in (1, 2, 3)]
        for left, right in zip(x, y):
            self.assertAlmostEqual(left, right, places=13)

    def test_source_blind_single_exponential_is_rank_deficient(self):
        # A bit toggled at every clock hop is independent of source k.
        values = [math.exp(-2 * n * .7) for n in (1, 2, 3)]
        with self.assertRaises(ValueError):
            infer_ratio_from_three_lags(*values)

    def test_small_unreported_timestamp_shift_breaks_model_consistency(self):
        values = [correlation(2, 1, .7), correlation(2, 1, 1.41),
                  correlation(2, 1, 2.1)]
        with self.assertRaisesRegex(ValueError, "consistency"):
            infer_ratio_from_three_lags(*values)

    def test_unobserved_sampling_times_create_exact_cross_ratio_alias(self):
        # Model A: a/b=2 at regular times. Model B: a/b=1 at unequal
        # times. Both yield the same three measured bit correlations.
        observations = [correlation(2, 1, n * .7) for n in (1, 2, 3)]
        other_times = [inverse_time(1, 1, v) for v in observations]
        self.assertTrue(all(x < y for x, y in zip(other_times, other_times[1:])))
        gaps = [other_times[0], other_times[1] - other_times[0],
                other_times[2] - other_times[1]]
        self.assertGreater(max(gaps) - min(gaps), .1)
        for t, target in zip(other_times, observations):
            self.assertAlmostEqual(correlation(1, 1, t), target, places=13)
        self.assertAlmostEqual(infer_ratio_from_three_lags(*observations), 2, places=8)


if __name__ == "__main__":
    unittest.main(verbosity=2)
