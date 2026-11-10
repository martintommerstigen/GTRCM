"""Eik kilde-retur: two recorders and a common missingness mechanism.

Exact finite probability counterexample.  All probabilities are conditional on
one assigned order, and are rational (fractions of 1/8).
"""
from fractions import Fraction as F
from itertools import product
import unittest

ORDERS = (0, 1)
REPORTS = (0, 1)
CAPTURED = ((1, 0), (0, 1), (1, 1))
ALL_CAPTURE = ((0, 0),) + CAPTURED


def model(missing_y0_eighths=(1, 1)):
    """Return P(y, recorder_A, recorder_B | assigned_order).

    Observed captured cells are all 1/8.  Two unseen eighths per order
    are split between y=0 and y=1, without changing any observable.
    """
    assert len(missing_y0_eighths) == 2
    out = {}
    for order, k in zip(ORDERS, missing_y0_eighths):
        assert k in (0, 1, 2)
        for y in REPORTS:
            for a, b in CAPTURED:
                out[(order, y, a, b)] = F(1, 8)
            out[(order, y, 0, 0)] = F(k if y == 0 else 2 - k, 8)
    return out


def visible(m):
    """What an authenticated order/attempt ledger plus two recorders sees.

    For no capture, y is unavailable, but total attempts remain known.
    """
    return {
        order: {
            'captured': {(y, a, b): m[(order, y, a, b)]
                         for y in REPORTS for a, b in CAPTURED},
            'missing_count_fraction': sum((m[(order, y, 0, 0)] for y in REPORTS), F()),
            'attempt_fraction': sum((m[(order, y, a, b)]
                                     for y in REPORTS for a, b in ALL_CAPTURE), F()),
        }
        for order in ORDERS
    }


def true_y1_rate(m, order):
    return sum((m[(order, 1, a, b)] for a, b in ALL_CAPTURE), F())


def conditional_independence(m, order, y):
    """A and B are independent conditional on order and y iff determinant=0."""
    p = lambda a, b: m[(order, y, a, b)]
    return p(1, 1) * p(0, 0) == p(1, 0) * p(0, 1)


class TwoRecorderCounterexample(unittest.TestCase):
    def test_all_nine_models_are_valid_distributions(self):
        for ks in product(range(3), repeat=2):
            m = model(ks)
            for order in ORDERS:
                self.assertEqual(sum((m[(order, y, a, b)]
                                      for y in REPORTS for a, b in ALL_CAPTURE), F()), 1)
                self.assertTrue(all(m[(order, y, a, b)] >= 0
                                    for y in REPORTS for a, b in ALL_CAPTURE))

    def test_nine_different_latent_splits_same_full_observed_data(self):
        baseline = visible(model((1, 1)))
        for ks in product(range(3), repeat=2):
            self.assertEqual(visible(model(ks)), baseline)

    def test_attempts_and_loss_known_but_y_of_missing_unknown(self):
        v = visible(model((2, 0)))
        for order in ORDERS:
            self.assertEqual(v[order]['attempt_fraction'], 1)
            self.assertEqual(v[order]['missing_count_fraction'], F(1, 4))
            self.assertEqual(sum(v[order]['captured'].values(), F()), F(3, 4))

    def test_independent_baseline(self):
        m = model((1, 1))
        self.assertTrue(all(conditional_independence(m, order, y)
                            for order in ORDERS for y in REPORTS))
        self.assertEqual([true_y1_rate(m, order) for order in ORDERS], [F(1, 2)] * 2)

    def test_common_failure_reverses_hidden_signal_by_order(self):
        m = model((2, 0))
        self.assertEqual([true_y1_rate(m, order) for order in ORDERS], [F(3, 8), F(5, 8)])
        self.assertFalse(conditional_independence(m, 0, 0))
        self.assertFalse(conditional_independence(m, 1, 1))

    def test_all_identifiable_bounds_are_exact(self):
        effects = set()
        for ks in product(range(3), repeat=2):
            m = model(ks)
            effects.add(true_y1_rate(m, 1) - true_y1_rate(m, 0))
        self.assertEqual(effects, {F(-1, 4), F(-1, 8), F(0), F(1, 8), F(1, 4)})

    def test_capture_recapture_reconstruction_is_conditional(self):
        # With conditional independence, unseen y cell is q10*q01/q11=1/8.
        m = model((1, 1))
        for order in ORDERS:
            for y in REPORTS:
                predicted = (m[(order, y, 1, 0)] * m[(order, y, 0, 1)]
                             / m[(order, y, 1, 1)])
                self.assertEqual(predicted, m[(order, y, 0, 0)])
        # The same reconstruction is wrong for an observationally identical model.
        n = model((2, 0))
        self.assertNotEqual(n[(0, 0, 0, 0)], F(1, 8))

    def test_cutting_common_missingness_restores_signal(self):
        # If y is externally recorded on every assigned attempt, latent models separate.
        a, b = model((1, 1)), model((2, 0))
        self.assertNotEqual([true_y1_rate(a, o) for o in ORDERS],
                            [true_y1_rate(b, o) for o in ORDERS])


if __name__ == '__main__':
    unittest.main()
