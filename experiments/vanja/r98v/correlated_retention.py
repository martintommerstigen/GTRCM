"""R98V: temporal persistence can defeat a one-shot optimal XOR in two observations.

Exact conditional classical Markov DER/NEG. The one-shot stopped laws are
imported unchanged from R96V. The NEW temporal copy/refresh transition is
stipulated, not generated from P0 or a physical memory/reset apparatus.
"""
from fractions import Fraction as F
from itertools import product
import unittest

from experiments.vanja.r96v.joint_clock_flag import (
    BlindRoot, independent_joint_at_blind_root,
)
from experiments.vanja.r97v.multitrial_parity_information import exact_sign

STATES = ((0, 0), (0, 1), (1, 0), (1, 1))


def laws():
    return independent_joint_at_blind_root(5), independent_joint_at_blind_root(4)


def transition(p, rho):
    """Stationary copy-or-refresh kernel T(x,y)=rho*[x=y]+(1-rho)*p(y)."""
    rho = F(rho)
    if not 0 <= rho <= 1:
        raise ValueError("rho outside [0,1]")
    return {(x, y): rho * int(x == y) + (1-rho)*p[y]
            for x, y in product(STATES, repeat=2)}


def paths(p, rho):
    t = transition(p, rho)
    return {(x, y): p[x]*t[x, y]
            for x, y in product(STATES, repeat=2)}


def parity_paths(p):
    out = {(a, b): BlindRoot() for a, b in product((0, 1), repeat=2)}
    for (x, y), v in p.items():
        out[(x[0]^x[1], y[0]^y[1])] += v
    return out


def exact_tv(p, q):
    """Exact Q(r*) total variation, sign-certified with R97V root bracket."""
    return sum(((q[x]-p[x])*exact_sign(q[x]-p[x]) for x in p),
               BlindRoot()) / 2


class CorrelatedRetentionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p0, cls.p1 = laws()

    def test_original_single_shot_laws_and_blind_marginals(self):
        p0, p1 = self.p0, self.p1
        for p in (p0, p1):
            self.assertEqual(sum(p.values()), 1)
            self.assertEqual(p[(1, 0)]+p[(1, 1)], F(1, 7))
        for z in (0, 1):
            self.assertEqual(sum(p1[(z, f)]-p0[(z, f)] for f in (0, 1)), 0)
        for f in (0, 1):
            self.assertEqual(sum(p1[(z, f)]-p0[(z, f)] for z in (0, 1)), 0)
        self.assertEqual(exact_tv(p0, p1),
                         exact_tv({w:sum((p0[s] for s in STATES if s[0]^s[1]==w),
                                         BlindRoot()) for w in (0, 1)},
                                  {w:sum((p1[s] for s in STATES if s[0]^s[1]==w),
                                         BlindRoot()) for w in (0, 1)}))

    def test_kernel_stochastic_stationary_and_same_one_shot(self):
        for p, rho in ((self.p0, F(0)), (self.p1, F(1, 2)),
                       (self.p0, F(1, 2)), (self.p1, F(1))):
            t = transition(p, rho)
            h = paths(p, rho)
            for x in STATES:
                self.assertEqual(sum(t[x, y] for y in STATES), 1)
                self.assertTrue(all(exact_sign(t[x, y]) >= 0 for y in STATES))
                self.assertEqual(sum(h[x, y] for y in STATES), p[x])
            for y in STATES:
                self.assertEqual(sum(h[x, y] for x in STATES), p[y])
        with self.assertRaises(ValueError):
            transition(self.p0, F(-1, 10))
        with self.assertRaises(ValueError):
            transition(self.p1, F(11, 10))

    def test_common_persistence_preserves_two_step_tv_for_all_rho(self):
        # For each full path, the contrast is affine in common rho.
        # At rho=0 the sign depends only on its two XOR values (R97V).
        # At rho=1 the sign is the same or zero. Hence the sign is
        # constant within each XOR fiber for every common rho in [0,1].
        for rho in (F(0), F(1)):
            a, b = paths(self.p0, rho), paths(self.p1, rho)
            for x, y in a:
                w = (x[0]^x[1], y[0]^y[1])
                expected = -1 if w == (0, 0) else 1
                self.assertIn(exact_sign(b[x, y]-a[x, y]), (0, expected))
        for rho in (F(0), F(1, 3), F(1, 2), F(1)):
            a, b = paths(self.p0, rho), paths(self.p1, rho)
            self.assertEqual(exact_tv(a, b),
                             exact_tv(parity_paths(a), parity_paths(b)))

    def test_different_persistence_strict_loss_at_two(self):
        # New protocol: P0 refreshes each time; P1 copies with probability 1/2.
        # Both one-step distributions are exactly R96V's unchanged laws.
        a, b = paths(self.p0, F(0)), paths(self.p1, F(1, 2))
        x = (0, 0)
        y = (1, 1)
        positive = b[x, x]-a[x, x]
        negative = a[x, y]-b[x, y]
        # Both paths have XOR history (0,0), but opposite likelihood signs.
        self.assertEqual(exact_sign(positive), 1)
        self.assertEqual(exact_sign(negative), 1)
        self.assertEqual(exact_sign(positive-F(1, 25)), 1)
        self.assertEqual(exact_sign(negative-F(1, 25)), 1)
        gap = exact_tv(a, b)-exact_tv(parity_paths(a), parity_paths(b))
        self.assertEqual(exact_sign(gap-F(1, 25)), 1)
        self.assertAlmostEqual(float(exact_tv(a, b)), 0.1377029426105, places=11)
        self.assertAlmostEqual(float(exact_tv(parity_paths(a), parity_paths(b))),
                               0.0376251745271, places=11)
        self.assertAlmostEqual(float(gap), 0.1000777680834, places=11)


if __name__ == "__main__":
    unittest.main(verbosity=2)
