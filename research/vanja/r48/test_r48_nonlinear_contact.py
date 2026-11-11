"""R48/C68: synthetic nonlinear detector-transfer negative controls (REP only)."""
from fractions import Fraction as F
import unittest

S = {'A': (F(1, 2), F(2)), 'B': (F(3, 4), F(3, 2))}


def transfer(x, tau):
    return x / (1 + tau*x)


def observed(tau1, tau2):
    return {(s, d): tuple(transfer(x, tau) for x in rates)
            for s, rates in S.items()
            for d, tau in (('D1', tau1), ('D2', tau2))}


def cycle(y, k):
    return y['A', 'D1'][k] * y['B', 'D2'][k] == y['A', 'D2'][k] * y['B', 'D1'][k]


class NonlinearContactControls(unittest.TestCase):
    def test_same_nonlinear_transfer_passes_all_cycles_but_biases_ratio_of_ratios(self):
        y = observed(F(1, 5), F(1, 5))
        self.assertTrue(all(cycle(y, k) for k in (0, 1)))
        a = y['A', 'D1'][1]/y['A', 'D1'][0]
        b = y['B', 'D1'][1]/y['B', 'D1'][0]
        self.assertEqual(a/b, F(286, 161))
        self.assertNotEqual(a/b, (S['A'][1]/S['A'][0])/(S['B'][1]/S['B'][0]))

    def test_different_stable_nonlinear_transfers_fail_cycles(self):
        y = observed(F(1, 5), F(1, 10))
        self.assertFalse(cycle(y, 0))
        self.assertFalse(cycle(y, 1))

    def test_known_nonlinear_transfer_can_be_inverted(self):
        tau = F(1, 5)
        y = observed(tau, tau)
        for s in S:
            for d in ('D1', 'D2'):
                self.assertEqual(tuple(v/(1-tau*v) for v in y[s, d]), S[s])

    def test_zero_deadtime_reproduces_true_ratio_and_cycles(self):
        y = observed(F(0), F(0))
        self.assertTrue(all(cycle(y, k) for k in (0, 1)))
        a = y['A', 'D1'][1]/y['A', 'D1'][0]
        b = y['B', 'D1'][1]/y['B', 'D1'][0]
        self.assertEqual(a/b, F(2))


if __name__ == '__main__':
    unittest.main(verbosity=2)
