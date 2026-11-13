"""R90V: exact Poisson-stop endpoint discrimination in the unchanged R83/R88 models.

Conditional representation, not a P0-to-natural-law generation. The independent
one-shot sampling event has a chosen rate and an ideal absorbing record.
"""
from fractions import Fraction as F
from itertools import product
import unittest

from experiments.vanja.r89v import endpoint_clock_falsifier as r89


def solve_fraction(A, b):
    """Exact rational Gaussian elimination; no floating-point inference."""
    A = [list(row) for row in A]
    b = list(b)
    n = len(b)
    for j in range(n):
        pivot = next((i for i in range(j, n) if A[i][j]), None)
        if pivot is None:
            raise ValueError("singular stopping-time system")
        if pivot != j:
            A[j], A[pivot] = A[pivot], A[j]
            b[j], b[pivot] = b[pivot], b[j]
        diag = A[j][j]
        for k in range(j, n):
            A[j][k] /= diag
        b[j] /= diag
        for i in range(j + 1, n):
            mult = A[i][j]
            if not mult:
                continue
            for k in range(j, n):
                A[i][k] -= mult * A[j][k]
            b[i] -= mult * b[j]
    for j in range(n - 1, -1, -1):
        for i in range(j):
            mult = A[i][j]
            if mult:
                b[i] -= mult * b[j]
                A[i][j] = F(0)
    return b


def stopped_endpoints(model, a, beta, feedback=True):
    """F_c^beta = P(k_tau != k_0 | c_0=c), tau ~ Exp(beta).

    This integrates out a one-shot sampling time; it does NOT give the sampler
    a free reset, a reversible latch, or an internally generated rate.
    """
    beta = F(beta)
    assert beta > 0 and a > 0
    states = tuple(product((0, 1), repeat=5 if model == "r83" else 4))
    Q, _ = r89.prior.generator(
        states, lambda s: r89.events(model, s, a, feedback))
    n = len(states)
    answers = {}
    for initial_k in (0, 1):
        A = [[beta * int(i == j) - Q[i][j] for j in range(n)]
             for i in range(n)]
        b = [beta * int(s[0] != initial_k) for s in states]
        u = solve_fraction(A, b)
        assert all(F(0) <= v <= F(1) for v in u)
        # Independent exact residual check.
        assert all(sum((beta * int(i == j) - Q[i][j]) * u[j]
                       for j in range(n)) == b[i] for i in range(n))
        answers[initial_k] = u
    return tuple(
        sum((answers[s[0]][i] for i, s in enumerate(states)
             if s[1] == c), F(0)) / F(n, 2)
        for c in (0, 1)
    )


def contrast(model, a, beta, feedback=True):
    f0, f1 = stopped_endpoints(model, a, beta, feedback)
    return f1 - f0


def noisy_clock_and_endpoints_contrast(delta, clock_error, endpoint_error):
    """Symmetric independent readout errors; uniform initial clock bit."""
    e, p = F(clock_error), F(endpoint_error)
    assert F(0) <= e <= F(1, 2)
    assert F(0) <= p <= F(1, 2)
    return (1 - 2 * e) * (1 - 2 * p)**2 * delta


class PoissonStopTests(unittest.TestCase):
    def test_exact_positive_contrast_at_beta_five(self):
        for a, lo, hi in ((1, F(894, 100000), F(896, 100000)),
                          (2, F(1071, 100000), F(1073, 100000))):
            d = contrast("r83", a, 5)
            self.assertLess(lo, d)
            self.assertLess(d, hi)
            self.assertEqual(contrast("det", a, 5), F(0))
            print("a", a, "beta=5", "R83 delta", float(d),
                  "detector delta", 0)

    def test_detector_clock_symmetry_for_multiple_sampling_rates(self):
        for a in (1, 2):
            for beta in (1, 5, 20):
                f0, f1 = stopped_endpoints("det", a, beta)
                self.assertEqual(f0, f1)

    def test_no_feedback_control_is_independent_source_flip(self):
        for model in ("r83", "det"):
            for a in (1, 2):
                for beta in (1, 5):
                    f0, f1 = stopped_endpoints(model, a, beta, False)
                    expected = F(a, beta + 2*a)
                    self.assertEqual((f0, f1), (expected, expected))

    def test_nonmonotone_finite_bandwidth_control(self):
        for a in (1, 2):
            slow = contrast("r83", a, 1)
            middle = contrast("r83", a, 5)
            fast = contrast("r83", a, 20)
            self.assertGreater(middle, slow)
            self.assertGreater(middle, fast)

    def test_short_time_coefficient_from_unchanged_generator(self):
        for a in (1, 2):
            s0 = r89.initial_flip_slope("r83", a, 1, 0)
            s1 = r89.initial_flip_slope("r83", a, 1, 1)
            self.assertEqual(s1 - s0, F(a, 8))
            self.assertEqual(
                r89.initial_flip_slope("det", a, 1, 1) -
                r89.initial_flip_slope("det", a, 1, 0), F(0))

    def test_noisy_access_factor_and_complete_erasure(self):
        for a in (1, 2):
            delta = contrast("r83", a, 5)
            observed = noisy_clock_and_endpoints_contrast(
                delta, F(1, 10), F(1, 5))
            self.assertEqual(observed, F(36, 125) * delta)
            self.assertGreater(observed, 0)
            self.assertEqual(noisy_clock_and_endpoints_contrast(
                delta, F(1, 2), 0), F(0))
            self.assertEqual(noisy_clock_and_endpoints_contrast(
                delta, 0, F(1, 2)), F(0))


if __name__ == "__main__":
    unittest.main(verbosity=2)
