"""R79V: source-law discrimination through R78V's SWAP reader.
REP: chosen 16-state CTMC, labeled preparation, chosen rates and time.
DER: fourth-order response and short-time Bernoulli Chernoff gates.
NEG: preparation-specific finite-time readout blind spot.
No GTRCM-generated natural law or measured physical experiment.
"""
from fractions import Fraction as F
from itertools import product
from math import exp, log, ceil
import unittest

STATES = tuple(product((0, 1), repeat=4))


def edges(a=1, b=1, d=1, *, contextual=True):
    a, b, d = F(a), F(b), F(d)
    if a < 0 or b <= 0 or d < 0:
        raise ValueError('a,d >= 0 and b > 0 required')
    q = {}
    for k, c, m, r in STATES:
        row = {}
        if a:
            row[(1-k, c, m, r)] = a
        row[(k, 1-c, m ^ (k if contextual else 1), r)] = b
        if d and m != r:
            row[(k, c, r, m)] = d
        q[(k, c, m, r)] = row
    return q


def reader_derivatives(a, b, d, m0, order=4):
    """Exact p^(n)(0) for P(r_t=1 | prepared m0, r0=0)."""
    q = edges(a, b, d)
    f = {s: F(s[3]) for s in STATES}
    values = []
    for _ in range(order+1):
        values.append(sum((f[s]/4 for s in STATES if s[2] == m0 and s[3] == 0), F(0)))
        f = {s: sum((rate * (f[y]-f[s]) for y, rate in row.items()), F(0))
             for s, row in q.items()}
    return tuple(values)


def reader_prob(a, b, d, m0, t, *, contextual=True, terms=250):
    """Full 16-state forward uniformization, not Taylor formulas."""
    if t < 0 or terms < 1 or m0 not in (0, 1):
        raise ValueError('invalid readout input')
    q = edges(a, b, d, contextual=contextual)
    rate = max(float(sum(row.values())) for row in q.values())
    if rate == 0:
        return 0.0
    p = {s: (0.25 if s[2] == m0 and s[3] == 0 else 0.0) for s in STATES}
    weight = exp(-rate*t)
    total = 0.0
    for n in range(terms):
        total += weight*sum(p[s] for s in STATES if s[3] == 1)
        nxt = {s: p[s]*(1-float(sum(q[s].values()))/rate) for s in STATES}
        for s, row in q.items():
            for y, r in row.items():
                nxt[y] += p[s]*float(r)/rate
        p = nxt
        weight *= rate*t/(n+1)
    if weight > 1e-12:
        raise RuntimeError('insufficient Poisson truncation')
    return total


def chernoff_bernoulli(p, q):
    """Chernoff information in nats per IID reader outcome."""
    if not (0 < p < 1 and 0 < q < 1):
        raise ValueError('non-degenerate Bernoulli probabilities required')
    if p == q:
        return 0.0
    def affinity(s):
        return p**s*q**(1-s) + (1-p)**s*(1-q)**(1-s)
    lo, hi = 0.0, 1.0
    golden = (5**0.5-1)/2
    x1, x2 = hi-golden*(hi-lo), lo+golden*(hi-lo)
    f1, f2 = affinity(x1), affinity(x2)
    for _ in range(95):
        if f1 > f2:
            lo, x1, f1 = x1, x2, f2
            x2 = lo+golden*(hi-lo)
            f2 = affinity(x2)
        else:
            hi, x2, f2 = x2, x1, f1
            x1 = hi-golden*(hi-lo)
            f1 = affinity(x1)
    return -log(min(f1, f2))


def information(a1, a2, b, d, m0, t):
    p = reader_prob(a1, b, d, m0, t)
    q = reader_prob(a2, b, d, m0, t)
    return chernoff_bernoulli(p, q)


def certified_by_chernoff_n(C, error=0.05):
    """Sufficient IID n using Bayes error <= exp(-n*C)/2."""
    if not (C > 0 and 0 < error < 0.5):
        raise ValueError('positive information and error in (0,1/2) required')
    return ceil(log(1/(2*error))/C)


def blind_time(a1=1, a2=2, b=1, d=1, m0=1, lo=4.7, hi=4.8):
    def delta(t):
        return reader_prob(a2,b,d,m0,t)-reader_prob(a1,b,d,m0,t)
    f_lo, f_hi = delta(lo), delta(hi)
    if f_lo*f_hi >= 0:
        raise ValueError('no sign change in selected bracket')
    for _ in range(55):
        mid=(lo+hi)/2
        f_mid=delta(mid)
        if f_mid*f_lo>0:
            lo,f_lo=mid,f_mid
        else:
            hi,f_hi=mid,f_mid
    return (lo+hi)/2


class R79Tests(unittest.TestCase):
    def test_inherited_reversible_generator(self):
        for a,b,d in ((1,1,1),(2,1,1),(F(1,2),F(3,2),F(2,3))):
            q=edges(a,b,d)
            self.assertEqual(len(q),16)
            for x,row in q.items():
                for y,r in row.items():
                    self.assertEqual(r,q[y][x])

    def test_exact_preparation_specific_derivatives(self):
        for a,b,d in ((F(1),F(1),F(1)),(F(2),F(1),F(1)),
                      (F(1,2),F(3,2),F(2,3))):
            x=reader_derivatives(a,b,d,0)
            y=reader_derivatives(a,b,d,1)
            self.assertEqual(x[:4],(0,0,b*d/2,-b*d*(b+d)))
            self.assertEqual(y[:4],(0,d,-d*(b+4*d)/2,d*(b*b+2*b*d+4*d*d)))
            self.assertEqual(x[4],b*d*(a*b+2*b*b+3*b*d+2*d*d))
            self.assertEqual(y[4],-d*(a*b*b+2*b**3+5*b*b*d+6*b*d*d+8*d**3))
            self.assertEqual(y[4]-x[4],-2*d*(a*b*b+2*b**3+4*b*b*d+4*b*d*d+4*d**3))

    def test_exact_source_gate_both_preparations(self):
        for m0,sign in ((0,1),(1,-1)):
            x=reader_derivatives(1,1,1,m0)
            y=reader_derivatives(2,1,1,m0)
            self.assertEqual(x[:4],y[:4])
            self.assertEqual(y[4]-x[4],sign)

    def test_r78_numerical_regression(self):
        for a,expected in ((1,(.0913723655839589,.3876322320661868)),
                           (2,(.09542992624218248,.3852072579789918))):
            for m0 in (0,1):
                self.assertAlmostEqual(reader_prob(a,1,1,m0,1),expected[m0],places=12)

    def test_information_and_sufficient_sample_bounds(self):
        C0=information(1,2,1,1,0,1)
        C1=information(1,2,1,1,1,1)
        self.assertAlmostEqual(C0,2.43068703427e-5,delta=2e-12)
        self.assertAlmostEqual(C1,3.10023804431e-6,delta=2e-12)
        self.assertGreater(C0,7*C1)
        self.assertEqual(certified_by_chernoff_n(C0),94730)
        self.assertEqual(certified_by_chernoff_n(C1),742713)

    def test_short_time_information_order(self):
        t=0.05
        C0=information(1,2,1,1,0,t)
        C1=information(1,2,1,1,1,t)
        self.assertAlmostEqual(C0/(t**6/1152),1,delta=.35)
        self.assertAlmostEqual(C1/(t**7/4608),1,delta=.35)
        self.assertAlmostEqual(C0/C1,4/t,delta=15)

    def test_preparation_specific_blind_time(self):
        t=blind_time()
        self.assertAlmostEqual(t,4.75828937363,places=7)
        p1=reader_prob(1,1,1,1,t)
        p2=reader_prob(2,1,1,1,t)
        self.assertAlmostEqual(p1,p2,places=12)
        self.assertAlmostEqual(p1,.476531889751,places=10)
        self.assertGreater(reader_prob(2,1,1,0,t)-reader_prob(1,1,1,0,t),.018)

    def test_three_unit_probe_is_more_informative_than_one(self):
        C1=information(1,2,1,1,0,1)
        C3=information(1,2,1,1,0,3)
        self.assertGreater(C3,7*C1)
        self.assertEqual(certified_by_chernoff_n(C3),12724)

    def test_no_reader_and_source_blind_controls(self):
        for m0 in (0,1):
            self.assertEqual(reader_prob(1,1,0,m0,1),0)
            self.assertAlmostEqual(reader_prob(1,1,1,m0,1,contextual=False),
                                   reader_prob(2,1,1,m0,1,contextual=False),places=13)

    def test_common_rate_gauge(self):
        for m0 in (0,1):
            self.assertAlmostEqual(reader_prob(1,2,3,m0,1.3),
                                   reader_prob(5,10,15,m0,1.3/5),places=12)

    def test_identical_laws_zero_information(self):
        self.assertEqual(information(1,1,1,1,0,1),0)
        self.assertEqual(information(1,1,1,1,1,1),0)

    def test_invalid_inputs(self):
        with self.assertRaises(ValueError):reader_prob(1,0,1,0,1)
        with self.assertRaises(ValueError):reader_prob(1,1,1,0,-1)
        with self.assertRaises(ValueError):certified_by_chernoff_n(0)
        with self.assertRaises(ValueError):blind_time(lo=1,hi=2)


if __name__=='__main__':
    unittest.main(verbosity=2)
