"""R97V: exact multi-trial information audit of R96V's XOR witness.

The generator and its exact quadratic-field stopped law are imported UNCHANGED
from R96V. No P0->natural-law GEN or autonomous physical comparator is claimed.
"""
from fractions import Fraction as F
from itertools import product
from math import log, prod
import unittest

from experiments.vanja.r96v.joint_clock_flag import (
    BlindRoot, independent_joint_at_blind_root,
)

# Rational certificate for the positive root of 4r^2+17r-35.
LO = F(1517200571083, 10**12)
HI = F(1517200571084, 10**12)
STATES = ((0, 0), (0, 1), (1, 0), (1, 1))


def polynomial(r):
    return 4*r*r + 17*r - 35


def exact_sign(x):
    """Certify the sign of a+b*r* without floating-point decisions."""
    x = BlindRoot.asroot(x)
    if not x:
        return 0
    left, right = x.a+x.b*LO, x.a+x.b*HI
    if left > 0 and right > 0:
        return 1
    if left < 0 and right < 0:
        return -1
    raise AssertionError("Root bracket too wide to certify sign")


def stopped_laws():
    # R96V's independent killed-generator solve over Q(r*).
    return independent_joint_at_blind_root(5), independent_joint_at_blind_root(4)


def ratios(p0, p1):
    return {s:p1[s]/p0[s] for s in STATES}


def parity_law(p):
    return {w:sum((p[s] for s in STATES if s[0]^s[1] == w), BlindRoot())
            for w in (0, 1)}


def tv_float(a, b):
    return sum(abs(float(a[s])-float(b[s])) for s in a)/2


def tensor_float(p, n):
    return {seq:prod(float(p[s]) for s in seq) for seq in product(p, repeat=n)}


def kl_float(p, q):
    return sum(float(p[s])*log(float(p[s])/float(q[s])) for s in p)


class R97VTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p0, cls.p1 = stopped_laws()
        cls.q = ratios(cls.p0, cls.p1)

    def test_exact_root_bracket_and_unchanged_marginals(self):
        self.assertLess(polynomial(LO), 0)
        self.assertGreater(polynomial(HI), 0)
        self.assertEqual(4*BlindRoot(0,1)*BlindRoot(0,1)
                         +17*BlindRoot(0,1)-35, 0)
        for p in (self.p0, self.p1):
            self.assertEqual(sum(p.values()), 1)
            self.assertEqual(p[(1,0)]+p[(1,1)], F(1,7))
        self.assertEqual(sum(self.p1[(z,1)]-self.p0[(z,1)]
                             for z in (0,1)), 0)

    def test_certified_likelihood_ratio_intervals(self):
        # All comparisons are exact in Q(r*) with a rational root bracket.
        intervals = {
            (0,0):(F(9947,10000), F(9948,10000)),
            (1,1):(F(9611,10000), F(9613,10000)),
            (0,1):(F(12327,10000), F(12329,10000)),
            (1,0):(F(11534,10000), F(11535,10000)),
        }
        for s,(low,high) in intervals.items():
            self.assertEqual(exact_sign(self.q[s]-low), 1)
            self.assertEqual(exact_sign(high-self.q[s]), 1)
        self.assertEqual(exact_sign(self.q[(0,0)]-self.q[(1,1)]), 1)
        self.assertEqual(exact_sign(self.q[(0,1)]-self.q[(1,0)]), 1)

    def test_single_trial_tv_equality_but_kl_strict_loss(self):
        w0, w1 = parity_law(self.p0), parity_law(self.p1)
        # Exact sign table yields equality of one-shot TV.
        d = self.p1[(1,1)]-self.p0[(1,1)]
        self.assertEqual(exact_sign(d), -1)
        for s in STATES:
            expected = d if s in ((0,0),(1,1)) else -d
            self.assertEqual(self.p1[s]-self.p0[s], expected)
        self.assertAlmostEqual(tv_float(self.p0,self.p1),
                               tv_float(w0,w1), places=14)
        # The strict KL inequality also follows without numerics from the
        # log-sum equality condition: ratios differ within a parity class.
        self.assertNotEqual(self.q[(0,0)], self.q[(1,1)])
        self.assertNotEqual(self.q[(0,1)], self.q[(1,0)])
        self.assertGreater(kl_float(self.p1,self.p0)-kl_float(w1,w0),
                           8e-5)
        self.assertGreater(kl_float(self.p0,self.p1)-kl_float(w0,w1),
                           8e-5)

    def test_no_tv_loss_through_four_independent_trials(self):
        q = self.q
        # For any fixed XOR sequence with k odd outcomes in n trials,
        # every full-data likelihood ratio lies between these extrema.
        # At n<=4, k=0 is always below 1; k>=1 is always above 1.
        for n in range(1,5):
            for k in range(n+1):
                low = prod([q[(1,1)]]*(n-k)+[q[(1,0)]]*k)
                high = prod([q[(0,0)]]*(n-k)+[q[(0,1)]]*k)
                if k==0:
                    self.assertEqual(exact_sign(high-1), -1)
                else:
                    self.assertEqual(exact_sign(low-1), 1)
            full0,full1 = tensor_float(self.p0,n),tensor_float(self.p1,n)
            w0,w1 = parity_law(self.p0),parity_law(self.p1)
            xor0,xor1 = tensor_float(w0,n),tensor_float(w1,n)
            self.assertAlmostEqual(tv_float(full0,full1),
                                   tv_float(xor0,xor1), places=12)

    def test_five_trial_tv_strict_loss_exact_witness(self):
        q,p0=self.q,self.p0
        # Same XOR sequence (0,0,0,0,1), opposite likelihood decisions:
        # A=(11,11,11,11,10), B=(00,00,00,00,01).
        ra = prod([q[(1,1)]]*4+[q[(1,0)]])
        rb = prod([q[(0,0)]]*4+[q[(0,1)]])
        self.assertEqual(exact_sign(ra-1), -1)
        self.assertEqual(exact_sign(rb-1), 1)
        neg = prod([p0[(1,1)]]*4+[p0[(1,0)]])*(1-ra)
        pos = prod([p0[(0,0)]]*4+[p0[(0,1)]])*(rb-1)
        self.assertEqual(exact_sign(neg-F(6,10**8)), 1)
        self.assertEqual(exact_sign(pos-F(1,1000)), 1)
        # Therefore data processing is STRICT at five trials, with an
        # exact lower bound of 6e-8 on the TV gap.
        full0,full1=tensor_float(self.p0,5),tensor_float(self.p1,5)
        w0,w1=parity_law(self.p0),parity_law(self.p1)
        xor0,xor1=tensor_float(w0,5),tensor_float(w1,5)
        gap=tv_float(full0,full1)-tv_float(xor0,xor1)
        self.assertGreater(gap, 3e-7)
        self.assertLess(gap, 5e-7)


if __name__ == "__main__":
    unittest.main(verbosity=2)
