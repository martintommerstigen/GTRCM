"""Vanja R18: exact finite marked-Poisson source/access non-identifiability.

All rates/efficiencies are deliberately chosen REPRESENTATIONS, not natural constants.
No network, third-party code, hardware access, or model-weight claims.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, factorial
import unittest


def marks(rate, common_gate, efficiencies):
    """Exact observed rates of every nonempty downstream detector mark.

    A Poisson source with rate `rate` is passed by a common Bernoulli gate
    with probability `common_gate`. Each passed event is then independently
    registered by detector i with efficiency efficiencies[i].
    """
    assert rate > 0 and 0 < common_gate <= 1
    assert all(0 < e <= 1 for e in efficiencies)
    n = len(efficiencies)
    result = {}
    for bits in product((0, 1), repeat=n):
        if not any(bits):
            continue  # Invisible to the entire accessible detector repertoire.
        probability = F(1)
        for b, e in zip(bits, efficiencies):
            probability *= e if b else 1 - e
        result[bits] = rate * common_gate * probability
    return result


def detector_rate(mark_rates, detector):
    return sum((r for mask, r in mark_rates.items() if mask[detector]), F(0))


def coincidence_rate(mark_rates, a, b):
    return sum((r for mask, r in mark_rates.items() if mask[a] and mask[b]), F(0))


def poisson_pmf(rate, duration, count):
    return exp(-float(rate * duration)) * float(rate * duration)**count / factorial(count)


class CommonGateTests(unittest.TestCase):
    A = (F(2), F(1, 2))
    B = (F(4), F(1, 4))
    C = (F(1), F(1))
    eta = (F(4, 5), F(3, 5), F(2, 3))

    def test_exact_all_downstream_marks_equal(self):
        for n in (1, 2, 3):
            signatures = [marks(rate, gate, self.eta[:n]) for rate, gate in (self.A, self.B, self.C)]
            self.assertEqual(signatures[0], signatures[1])
            self.assertEqual(signatures[1], signatures[2])

    def test_source_rates_are_genuinely_distinct(self):
        self.assertEqual({self.A[0], self.B[0], self.C[0]}, {F(1), F(2), F(4)})

    def test_mark_rates_sum_to_observed_union(self):
        signature = marks(*self.A, self.eta[:2])
        self.assertEqual(signature[(1, 0)], F(8, 25))
        self.assertEqual(signature[(0, 1)], F(3, 25))
        self.assertEqual(signature[(1, 1)], F(12, 25))
        self.assertEqual(sum(signature.values()), F(23, 25))

    def test_marginal_and_coincidence_rates(self):
        signature = marks(*self.A, self.eta[:2])
        self.assertEqual(detector_rate(signature, 0), F(4, 5))
        self.assertEqual(detector_rate(signature, 1), F(3, 5))
        self.assertEqual(coincidence_rate(signature, 0, 1), F(12, 25))

    def test_capture_recapture_recovers_gate_rate_not_true_rate(self):
        for rate, gate in (self.A, self.B, self.C):
            signature = marks(rate, gate, self.eta)
            for a, b in ((0, 1), (0, 2), (1, 2)):
                inferred = detector_rate(signature, a) * detector_rate(signature, b) / coincidence_rate(signature, a, b)
                self.assertEqual(inferred, rate * gate)
                self.assertEqual(inferred, F(1))

    def test_entire_finite_window_count_law_equal(self):
        # Independent marking theorem: categories are independent Poisson processes.
        for duration in (F(1, 10), F(1), F(5, 2)):
            s1, s2 = marks(*self.A, self.eta[:2]), marks(*self.B, self.eta[:2])
            for count_tuple in product(range(5), repeat=3):
                p1 = 1.0
                p2 = 1.0
                for mask, k in zip(sorted(s1), count_tuple):
                    p1 *= poisson_pmf(s1[mask], duration, k)
                    p2 *= poisson_pmf(s2[mask], duration, k)
                self.assertAlmostEqual(p1, p2, places=15)

    def test_one_calibrated_upstream_witness_breaks_alias(self):
        witness_efficiency = F(1, 2)  # This must be independently calibrated.
        self.assertNotEqual(self.A[0] * witness_efficiency, self.B[0] * witness_efficiency)
        for rate, gate in (self.A, self.B):
            observed_upstream = rate * witness_efficiency
            inferred_rate = observed_upstream / witness_efficiency
            inferred_gate = F(1) / inferred_rate  # Downstream inferred rate is 1.
            self.assertEqual((inferred_rate, inferred_gate), (rate, gate))

    def test_relative_gate_modulation_does_not_set_absolute_scale(self):
        # Known relative gate factor q=1/2; no absolute gate calibration.
        for q in (F(1), F(1, 2)):
            self.assertEqual(self.A[0] * self.A[1] * q, self.B[0] * self.B[1] * q)

    def test_positive_coincidence_required_for_pair_inference(self):
        # Boundary: pair formula needs nonzero coincidence and conditional independence.
        signature = marks(*self.A, (F(4, 5), F(1, 10)))
        self.assertGreater(coincidence_rate(signature, 0, 1), 0)
        self.assertEqual(detector_rate(signature, 0) * detector_rate(signature, 1) / coincidence_rate(signature, 0, 1), F(1))

    def test_common_mode_invariance_for_arbitrary_positive_rescaling(self):
        # Gauge orbit: (lambda,c) -> (a lambda, c/a), a>=1.
        base = marks(F(7, 3), F(3, 7), self.eta)
        for a in (F(1), F(2), F(3, 2), F(10)):
            self.assertEqual(base, marks(F(7, 3) * a, F(3, 7) / a, self.eta))


if __name__ == '__main__':
    unittest.main(verbosity=2)
