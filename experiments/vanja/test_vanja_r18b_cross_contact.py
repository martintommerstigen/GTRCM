"""Vanja R18b: a cross-contact coincidence can break one common-gate alias.

The independence of U and the downstream gate *conditional on a source event*
is a substantive physical premise, not inferred merely from output labels.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def joint_marks(rate, shared_gate, upstream_eff, downstream_gate, downstream_eff):
    """Observed exact rates for every nonzero (U,A,B,...) mark."""
    assert rate > 0 and all(F(0) < x <= 1 for x in (shared_gate, upstream_eff, downstream_gate, *downstream_eff))
    out = {}
    for bits in product((0, 1), repeat=1 + len(downstream_eff)):
        if not any(bits):
            continue
        u, ds = bits[0], bits[1:]
        p_u = upstream_eff if u else 1 - upstream_eff
        if any(ds):
            p_ds = downstream_gate
            for b, eta in zip(ds, downstream_eff):
                p_ds *= eta if b else 1 - eta
        else:
            p_ds = 1 - downstream_gate + downstream_gate * _product(1 - eta for eta in downstream_eff)
        out[bits] = rate * shared_gate * p_u * p_ds
    return out


def _product(values):
    p = F(1)
    for v in values:
        p *= v
    return p


def rate_for(signature, positions):
    return sum((v for mark, v in signature.items() if all(mark[i] for i in positions)), F(0))


class CrossContactTests(unittest.TestCase):
    eta = (F(4, 5), F(3, 5))
    A = (F(2), F(1), F(1, 2), F(1, 2))  # lambda, shared, U-eff, D-gate
    B = (F(4), F(1), F(1, 4), F(1, 4))

    def signatures(self):
        return [joint_marks(lam, shared, up, gate, self.eta) for lam, shared, up, gate in (self.A, self.B)]

    def test_every_single_detector_rate_is_identical(self):
        a, b = self.signatures()
        for i in range(3):
            self.assertEqual(rate_for(a, (i,)), rate_for(b, (i,)))
        self.assertEqual([rate_for(a, (i,)) for i in range(3)], [F(1), F(4, 5), F(3, 5)])

    def test_downstream_pair_is_also_identical(self):
        a, b = self.signatures()
        self.assertEqual(rate_for(a, (1, 2)), rate_for(b, (1, 2)))
        self.assertEqual(rate_for(a, (1, 2)), F(12, 25))

    def test_cross_contact_coincidence_breaks_alias(self):
        a, b = self.signatures()
        self.assertEqual(rate_for(a, (0, 1)), F(2, 5))
        self.assertEqual(rate_for(b, (0, 1)), F(1, 5))
        self.assertNotEqual(rate_for(a, (0, 1)), rate_for(b, (0, 1)))

    def test_unknown_efficiencies_cancel_with_independent_cross_contact(self):
        for args in (self.A, self.B):
            s = joint_marks(*args, self.eta)
            estimated = rate_for(s, (0,)) * rate_for(s, (1,)) / rate_for(s, (0, 1))
            self.assertEqual(estimated, args[0])

    def test_shared_pre_gate_preserves_alias_even_with_cross_contact(self):
        x = joint_marks(F(2), F(1, 2), F(1, 2), F(1, 2), self.eta)
        y = joint_marks(F(4), F(1, 4), F(1, 2), F(1, 2), self.eta)
        self.assertEqual(x, y)
        for s in (x, y):
            estimated = rate_for(s, (0,)) * rate_for(s, (1,)) / rate_for(s, (0, 1))
            self.assertEqual(estimated, F(1))  # lambda * shared_gate

    def test_full_mark_probability_is_normalized_before_invisibility(self):
        for args in (self.A, self.B):
            s = joint_marks(*args, self.eta)
            self.assertGreater(sum(s.values()), 0)
            self.assertLess(sum(s.values()), args[0])


if __name__ == '__main__':
    unittest.main(verbosity=2)
