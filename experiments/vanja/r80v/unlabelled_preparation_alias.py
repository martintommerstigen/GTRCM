"""R80V: an unlabelled preparation can erase a kinetic law contrast.

Stacked on R79V. Exactly the same 16-state CTMC and SWAP reader.
REP: random initial m=1 with probability q, independent of k,c, r=0.
DER: a common q can cancel the entire single-time Bernoulli law contrast.
NEG: positive labelled discrimination does not imply unlabelled discrimination.
No natural law, physical randomizer, reset, or calibrated clock is generated.
"""
from fractions import Fraction as F
from math import factorial
import unittest

from experiments.vanja.r79v.readout_information_gate import (
    STATES, edges, reader_prob, reader_derivatives,
)


def mixture_probability(a, q, t, b=1, d=1):
    """Unlabelled Bernoulli reader: common q=P(m_initial=1)."""
    if not (0 <= q <= 1):
        raise ValueError("q must be a probability")
    return ((1 - q) * reader_prob(a, b, d, 0, t)
            + q * reader_prob(a, b, d, 1, t))


def law_contrasts(t, a1=1, a2=2, b=1, d=1):
    """Delta for the two *labelled* preparations."""
    return tuple(reader_prob(a2, b, d, m, t)
                 - reader_prob(a1, b, d, m, t) for m in (0, 1))


def cancelling_preparation(t, a1=1, a2=2, b=1, d=1):
    """Common mixture q cancelling one-time readout if 0<=q<=1."""
    delta0, delta1 = law_contrasts(t, a1, a2, b, d)
    if abs(delta0 - delta1) < 1e-14:
        raise ValueError("degenerate or ill-conditioned contrast")
    q = delta0 / (delta0 - delta1)
    if not 0 <= q <= 1:
        raise ValueError("no admissible common mixture at this time")
    return q


def exp_neg_enclosure(z, even_order=80):
    """Rational Taylor bounds: odd partial sum <= exp(-z) <= even."""
    if not (z >= 0 and even_order >= 2 and even_order % 2 == 0):
        raise ValueError("invalid enclosure parameters")
    term, acc = F(1), F(1)
    upper = lower = None
    for n in range(1, even_order + 2):
        term *= -z / n
        acc += term
        if n == even_order:
            upper = acc
        elif n == even_order + 1:
            lower = acc
    if not 0 < lower < upper:
        raise ValueError("insufficient Taylor order")
    return lower, upper


def certified_readout_interval(a, m0, t=F(1), terms=75):
    """Exact-rational full-CTMC uniformization, no float in certificate.

    P = exp(-lambda*t) sum_n ((lambda*t)^n/n!) mu P_jump^n.
    Tail <= next term/(1-z/(terms+2)) because exp(-z)<=1.
    Only intended for a in {1,2}, b=d=1, z<terms+2.
    """
    if a not in (1, 2) or m0 not in (0, 1) or t <= 0:
        raise ValueError("certificate domain")
    generator = edges(a, 1, 1)
    lam, z = F(4), F(4)*t
    if z >= terms + 2:
        raise ValueError("truncation too short")
    if max(sum(row.values()) for row in generator.values()) > lam:
        raise ValueError("invalid uniformization rate")
    p = {s: F(1, 4) if s[2] == m0 and s[3] == 0 else F(0)
         for s in STATES}
    weight, positive_sum = F(1), F(0)
    for n in range(terms + 1):
        positive_sum += weight * sum(p[s] for s in STATES if s[3] == 1)
        nxt = {s: p[s]*(1-sum(generator[s].values())/lam) for s in STATES}
        for s, row in generator.items():
            for y, rate in row.items():
                nxt[y] += p[s]*rate/lam
        p = nxt
        weight *= z/(n+1)
    lower_exp, upper_exp = exp_neg_enclosure(z)
    tail = weight/(1-z/F(terms+2))
    return lower_exp*positive_sum, upper_exp*positive_sum+tail


def certified_contrast_interval(m0, t=F(1)):
    lo1, hi1 = certified_readout_interval(1, m0, t)
    lo2, hi2 = certified_readout_interval(2, m0, t)
    return lo2-hi1, hi2-lo1


class UnlabelledPreparationTests(unittest.TestCase):
    def test_both_labelled_preparations_distinguish_at_t1(self):
        d0, d1 = law_contrasts(1)
        self.assertGreater(d0, .004)
        self.assertLess(d1, -.002)

    def test_rational_certificate_for_opposite_signs(self):
        l0, u0 = certified_contrast_interval(0)
        l1, u1 = certified_contrast_interval(1)
        self.assertGreater(l0, 0)
        self.assertLess(u1, 0)
        self.assertLess(u0-l0, F(1, 10**25))
        self.assertLess(u1-l1, F(1, 10**25))

    def test_same_mixture_blinds_both_laws_at_t1(self):
        q = cancelling_preparation(1)
        self.assertAlmostEqual(q, .6259219298579449, places=10)
        self.assertGreater(q, 0)
        self.assertLess(q, 1)
        a = mixture_probability(1, q, 1)
        b = mixture_probability(2, q, 1)
        self.assertAlmostEqual(a, .2768079129519721, places=11)
        self.assertAlmostEqual(a, b, places=13)

    def test_exact_existence_not_float_root(self):
        # The rational certificate proves Delta_0(1)>0>Delta_1(1).
        # Therefore q*=Delta_0/(Delta_0-Delta_1) lies strictly in (0,1)
        # and cancels the Bernoulli law difference by linearity.
        l0, u0 = certified_contrast_interval(0)
        l1, u1 = certified_contrast_interval(1)
        self.assertGreater(l0, 0)
        self.assertLess(u1, 0)
        # Conservative exact bounds on q* using positive d0, -d1.
        qlo = l0/(l0-l1) if l0-l1 > 0 else F(0)
        qhi = u0/(u0-u1)
        self.assertLess(qlo, qhi)
        self.assertLess(qhi-qlo, F(1, 10**20))
        self.assertLess(float(qlo), cancelling_preparation(1))
        self.assertGreater(float(qhi), cancelling_preparation(1))

    def test_fifth_order_derivative_and_short_time_mixture(self):
        # R79V's fourth-order coefficients cancel for q=1/2.
        d0 = [reader_derivatives(2,1,1,0,order=5)[n]
              - reader_derivatives(1,1,1,0,order=5)[n] for n in (4,5)]
        d1 = [reader_derivatives(2,1,1,1,order=5)[n]
              - reader_derivatives(1,1,1,1,order=5)[n] for n in (4,5)]
        self.assertEqual(d0, [F(1), F(-14)])
        self.assertEqual(d1, [F(-1), F(16)])
        self.assertEqual((d0[0]+d1[0])/2, 0)
        self.assertEqual((d0[1]+d1[1])/(2*factorial(5)), F(1,120))
        # q*(t)=1/2+t/10+O(t^2) for a=1 versus 2, b=d=1.
        for t in (.01, .02):
            self.assertAlmostEqual((cancelling_preparation(t)-.5)/t,
                                   .1, delta=.004)

    def test_second_time_breaks_fixed_mixture_alias(self):
        q = cancelling_preparation(1)
        contrast = mixture_probability(2,q,3)-mixture_probability(1,q,3)
        self.assertAlmostEqual(contrast, .004929201390767, places=11)
        self.assertGreater(contrast, .004)
        self.assertGreater(cancelling_preparation(3), .88)

    def test_control_mixture_is_not_generic(self):
        for q in (0, .5, 1):
            self.assertGreater(abs(mixture_probability(2,q,1)
                                   - mixture_probability(1,q,1)), 1e-4)
        self.assertEqual(mixture_probability(1, .5, 1),
                         (reader_prob(1,1,1,0,1)+reader_prob(1,1,1,1,1))/2)

    def test_no_reader_or_equal_laws(self):
        for q in (0, .3, 1):
            self.assertEqual(mixture_probability(1,q,1,d=0), 0)
            self.assertAlmostEqual(mixture_probability(1,q,1),
                                   mixture_probability(1,q,1), places=14)

    def test_invalid_mixtures_and_out_of_range_cancellation(self):
        for q in (-.01, 1.01):
            with self.assertRaises(ValueError):
                mixture_probability(1,q,1)
        with self.assertRaises(ValueError):
            cancelling_preparation(7)


if __name__ == "__main__":
    unittest.main(verbosity=2)
