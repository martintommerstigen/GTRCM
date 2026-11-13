"""R85V: stationary activity and full-path likelihood for R83V.

Imports the UNCHANGED R83V 32-state generator. All results are conditional.
Full trajectory access, event counting and physical reset remain unmodelled.
Run: python3 -m unittest -v experiments.vanja.r85v.equilibrium_path_activity
"""
from fractions import Fraction as F
from math import log
from random import Random
import unittest
from experiments.vanja.r83v import reciprocal_witness_feedback as r83

PI = F(1, len(r83.S))


def source_gate(s):
    k, c, m, r, w = s
    return F(1) + r83.ETA * w * c * r


def stationary_source_gate():
    return sum((source_gate(s) for s in r83.S), F(0)) * PI


def event_rates(a, clock_rate=F(1), scale=F(1)):
    """Stationary marked-event intensities; clock-rate is a counterfactual."""
    a, clock_rate, scale = F(a), F(clock_rate), F(scale)
    if min(a, clock_rate, scale) <= 0:
        raise ValueError('All rates must be positive')
    source = sum((a * source_gate(s) for s in r83.S), F(0)) * PI * scale
    return source, clock_rate * scale


def expected_counts(a, duration=F(1), clock_rate=F(1), scale=F(1)):
    duration = F(duration)
    if duration < 0:
        raise ValueError('Duration cannot be negative')
    source, clock = event_rates(a, clock_rate, scale)
    return duration * source, duration * clock


def path_log_likelihood_ratio(source_flips, gate_dwell, a, b):
    """Log(dP_a/dP_b) for a FULL time-marked path with common initial pi."""
    a, b = float(a), float(b)
    if min(a, b) <= 0 or source_flips < 0 or gate_dwell < 0:
        raise ValueError('Invalid likelihood argument')
    return source_flips * log(a / b) - (a - b) * gate_dwell


def stationary_path_kl_rate(a, b):
    a, b = float(a), float(b)
    if min(a, b) <= 0:
        raise ValueError('Rates must be positive')
    return float(stationary_source_gate()) * (a * log(a/b) + b - a)


def fisher_rate(a):
    a = F(a)
    if a <= 0:
        raise ValueError('Rate must be positive')
    return stationary_source_gate() / a


def time_reversal_entropy_production_rate(a):
    edges = {(s, dst): rate for s in r83.S
             for dst, rate in r83.transitions(s, a)}
    return sum((PI * rate * log(float(rate / edges[(dst, s)]))
                for (s, dst), rate in edges.items()), 0.)


def sample_event_counts(a, number_of_events=150000, seed=85):
    """Seeded embedded-chain control, NOT a physically embodied counter."""
    rng = Random(seed)
    s = r83.S[0]
    source = clock = 0
    for _ in range(number_of_events):
        transitions = r83.transitions(s, a)
        total = float(sum((rate for _, rate in transitions), F(0)))
        threshold = rng.random() * total
        acc = 0.
        for dest, rate in transitions:
            acc += float(rate)
            if threshold < acc:
                break
        else:
            dest = transitions[-1][0]
        if dest[0] != s[0]:
            source += 1
        if dest[1] != s[1]:
            clock += 1
        s = dest
    return source, clock


class EquilibriumPathActivityTests(unittest.TestCase):
    def test_imported_edges_are_reversible_and_uniform(self):
        for a in (1, 2):
            edges = {(s, dst): rate for s in r83.S
                     for dst, rate in r83.transitions(s, a)}
            for (s, dst), rate in edges.items():
                self.assertEqual(rate, edges[(dst, s)])
            self.assertEqual(time_reversal_entropy_production_rate(a), 0.)

    def test_gate_and_stationary_event_rates_exact(self):
        self.assertEqual(stationary_source_gate(), F(17, 16))
        self.assertEqual(event_rates(1), (F(17, 16), F(1)))
        self.assertEqual(event_rates(2), (F(17, 8), F(1)))
        self.assertEqual(expected_counts(2, F(3, 2)),
                         (F(51, 16), F(3, 2)))

    def test_clock_relative_ratio_and_common_scale_alias(self):
        for a in (1, 2):
            for scale in (F(1), F(7, 3), F(13, 5)):
                k, c = event_rates(a, scale=scale)
                self.assertEqual(k/c, F(17*a, 16))
            k, c = event_rates(a, clock_rate=F(3, 2))
            self.assertEqual(k/c, F(17*a, 24))

    def test_exact_likelihood_and_positive_path_kl(self):
        self.assertAlmostEqual(path_log_likelihood_ratio(2, 1.5, 2, 1),
                               2*log(2) - 1.5)
        self.assertAlmostEqual(stationary_path_kl_rate(1, 2),
                               17/16*(1-log(2)), places=14)
        self.assertAlmostEqual(stationary_path_kl_rate(2, 1),
                               17/16*(2*log(2)-1), places=14)
        self.assertGreater(stationary_path_kl_rate(1, 2), 0)
        self.assertGreater(stationary_path_kl_rate(2, 1), 0)
        self.assertEqual(stationary_path_kl_rate(1, 1), 0.)

    def test_full_path_fisher_and_score_identity(self):
        self.assertEqual(fisher_rate(1), F(17, 16))
        self.assertEqual(fisher_rate(2), F(17, 32))
        for a in (1, 2):
            expected_n, _ = expected_counts(a, F(5, 3))
            expected_dwell = F(5, 3)*stationary_source_gate()
            self.assertEqual(expected_n/F(a) - expected_dwell, 0)
            self.assertEqual(expected_n/F(a*a), F(5, 3)*fisher_rate(a))

    def test_seeded_event_count_sanity(self):
        for a in (1, 2):
            n_source, n_clock = sample_event_counts(a, seed=85+a)
            self.assertGreater(n_clock, 0)
            self.assertAlmostEqual(n_source/n_clock, 17*a/16, delta=.06)


if __name__ == '__main__':
    for a in (1, 2):
        print('law a=', a, 'source/clock count ratio=',
              float(event_rates(a)[0] / event_rates(a)[1]),
              'time-reversal entropy production=',
              time_reversal_entropy_production_rate(a))
    print('KL rate a=1 vs a=2:', stationary_path_kl_rate(1, 2))
    print('KL rate a=2 vs a=1:', stationary_path_kl_rate(2, 1))
    unittest.main()
