"""R89V: two-endpoint clock-conditioned falsifier for R83V vs R88V.

Uses unchanged source transition functions imported from R88V. Exact rational
uniformization bounds certify an endpoint contrast without ideal event counts.
All rates and states are assumed representations, not generated natural laws.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial
import unittest

from experiments.vanja.r88v import detector_backaction_alias as prior


def model_states(model):
    return tuple(product((0, 1), repeat=5 if model == "r83" else 4))


def events(model, s, a, feedback=True):
    if model == "r83":
        if feedback:
            return prior.r83_events(s, a)
        k, c, m, r, w = s
        original = list(prior.r83_events(s, a))
        original[0] = ((1-k, c, m, r, w), F(a), 0)
        return tuple(original)
    if model == "det":
        return prior.detector_events(s, a, feedback=feedback)
    raise ValueError(model)


def embedded_matrix(model, a, feedback=True, L=F(6)):
    states = model_states(model)
    Q, _ = prior.generator(states, lambda s: events(model, s, a, feedback))
    P = [[F(int(i == j)) + Q[i][j] / L for j in range(len(states))]
         for i in range(len(states))]
    assert all(all(x >= 0 for x in row) and sum(row) == 1 for row in P)
    return states, P


def exp_minus_bounds(z, n=20):
    """Alternating rational enclosure for exp(-z), 0 < z < 1."""
    assert F(0) < z < F(1) and n % 2 == 0
    term = total = F(1)
    high = low = None
    for i in range(1, n + 2):
        term *= -z / i
        total += term
        if i == n:
            high = total
        if i == n + 1:
            low = total
    assert F(0) < low < high
    return low, high


def endpoint_interval(model, a, condition_bit=1, condition_value=0,
                      T=F(1, 10), terms=12, feedback=True):
    """Certified P(k_T != k_0 | initial bit = value), uniform stationary start.

    condition_bit 1 = c; condition_bit 3 = p_c in the detector model.
    At each uniformization step no more than one transition occurs.
    """
    states, P = embedded_matrix(model, a, feedback)
    size = len(states)
    assert condition_bit < len(states[0]) and condition_bit != 0
    z = F(6) * T
    assert F(0) < z < 1 and terms >= 2
    accum = F(0)
    for initial_k in (0, 1):
        v = [F(int(s[0] == initial_k and s[condition_bit] == condition_value),
               size // 2) for s in states]
        weight = F(1)
        for order in range(terms + 1):
            accum += weight * sum(v[i] for i, s in enumerate(states)
                                  if s[0] != initial_k)
            if order < terms:
                v = [sum(v[i] * P[i][j] for i in range(size))
                     for j in range(size)]
                weight *= z / (order + 1)
    elo, ehi = exp_minus_bounds(z)
    tail = z ** (terms + 1) / factorial(terms + 1) / (1-z/F(terms+2))
    return elo * accum, ehi * accum + tail


def initial_flip_slope(model, a, bit, value, feedback=True):
    states = model_states(model)
    selected = [s for s in states if s[bit] == value]
    return sum((sum(rate for dst, rate, label in events(model, s, a, feedback)
                    if dst[0] != s[0]) for s in selected), F(0)) / len(selected)


def c_flip_symmetry_detector(a, feedback=True):
    """Generator equivariance under c -> 1-c (pc is unchanged)."""
    states = model_states("det")
    for s in states:
        k, c, pk, pc = s
        flip = (k, 1-c, pk, pc)
        left = sorted((dst, rate, label) for dst, rate, label in
                      events("det", flip, a, feedback))
        right = sorted(((dst[0], 1-dst[1], dst[2], dst[3]), rate, label)
                       for dst, rate, label in events("det", s, a, feedback))
        if left != right:
            return False
    return True


class EndpointClockFalsifierTests(unittest.TestCase):
    def test_source_generators_and_uniform_stations(self):
        for model in ("r83", "det"):
            for a in (1, 2):
                states = model_states(model)
                Q, _ = prior.generator(states, lambda s: events(model, s, a))
                self.assertTrue(all(sum(row) == 0 for row in Q))
                self.assertTrue(all(sum(Q[i][j] for i in range(len(states))) == 0
                                    for j in range(len(states))))

    def test_exact_initial_clock_slope(self):
        for a in (1, 2):
            self.assertEqual(initial_flip_slope("r83", a, 1, 0), F(a))
            self.assertEqual(initial_flip_slope("r83", a, 1, 1), F(9*a, 8))
            self.assertEqual(initial_flip_slope("det", a, 1, 0), F(17*a, 16))
            self.assertEqual(initial_flip_slope("det", a, 1, 1), F(17*a, 16))

    def test_detector_c_symmetry_all_times(self):
        for a in (1, 2):
            self.assertTrue(c_flip_symmetry_detector(a))

    def test_detector_feedback_visible_in_own_register(self):
        for a in (1, 2):
            self.assertEqual(initial_flip_slope("det", a, 3, 0), F(15*a, 16))
            self.assertEqual(initial_flip_slope("det", a, 3, 1), F(19*a, 16))
            self.assertEqual(initial_flip_slope("det", a, 3, 1, False), F(a))
            self.assertEqual(initial_flip_slope("det", a, 3, 0, False), F(a))

    def test_no_feedback_removes_r83_clock_contrast(self):
        for a in (1, 2):
            self.assertEqual(initial_flip_slope("r83", a, 1, 0, False), F(a))
            self.assertEqual(initial_flip_slope("r83", a, 1, 1, False), F(a))

    def test_certified_finite_time_clock_contrast(self):
        for a in (1, 2):
            r0 = endpoint_interval("r83", a, 1, 0)
            r1 = endpoint_interval("r83", a, 1, 1)
            d0 = endpoint_interval("det", a, 1, 0)
            d1 = endpoint_interval("det", a, 1, 1)
            self.assertGreater(r1[0]-r0[1], F(8, 1000) if a == 1 else F(13, 1000))
            self.assertLess(r1[1]-r0[0], F(1, 50))
            self.assertLess(max(d0[1]-d0[0], d1[1]-d1[0]), F(1, 10**10))
            self.assertEqual(d0, d1)
            print("a", a, "r83_c0", tuple(map(float, r0)),
                  "r83_c1", tuple(map(float, r1)),
                  "r88", tuple(map(float, d0)),
                  "certified_gap_lower", float(r1[0]-r0[1]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
