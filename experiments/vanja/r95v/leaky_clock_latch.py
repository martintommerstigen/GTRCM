"""GTRCM R95V: a leaky finite latch can erase R94V's clock-first-flip witness.

Conditional finite-state Markov derivation; not a natural-law or physical-reset GEN.
All theorem checks use Fraction arithmetic and independent killed generators.
"""
from fractions import Fraction as F
import unittest

# Certified outer bounds from R94V's exact two-rate matching solution.
V0 = (F(253, 25), F(1013, 100))
V1 = (F(627755, 100000), F(628183, 100000))
D1 = F(647265446649866012011475, 72338507706682905682333768)
D2 = F(10215927040843853714317525, 952893034563855784476324628)


def hazards(v):
    v = F(v)
    if v <= 0:
        raise ValueError('v must be positive')
    return 6*v/(1+v), v


def stop_laplace(v, s):
    u, v = hazards(v)
    s = F(s)
    if s < 0:
        raise ValueError('s must be nonnegative')
    d = u + v + u*v
    return (u*s+d)/(s*s+s*(2+u+v)+d)


def source_contrast(a, v0, v1):
    a = F(a)
    if a < 0:
        raise ValueError('a must be nonnegative')
    return (stop_laplace(v0, 2*a)-stop_laplace(v1, 2*a))/2


def leaky_flag(v, r):
    """P(flag=1 at stop) when clock flips set it, rate-r relaxation clears it.

    Clock parity Z flips at rate 1. Stop hazard is u when Z=0, v when Z=1.
    The flag does not influence clock, source, or sampler. Starts at (Z,F)=(0,0).
    """
    v, r = F(v), F(r)
    hazards(v)
    if r < 0:
        raise ValueError('r must be nonnegative')
    numerator = r*v*v + 2*r*v + 7*r + 7*(v+1)**2
    denominator = 7*(r+v+1)*(r*(v+1)+7*v+1)
    return numerator/denominator


def exact_linear_solve(a, b):
    n = len(b)
    rows = [[F(a[i][j]) for j in range(n)]+[F(b[i])] for i in range(n)]
    for j in range(n):
        p = next((k for k in range(j,n) if rows[k][j]), None)
        if p is None:
            raise ValueError('singular generator')
        rows[j], rows[p] = rows[p], rows[j]
        pivot = rows[j][j]
        rows[j] = [x/pivot for x in rows[j]]
        for i in range(n):
            if i != j:
                mult = rows[i][j]
                rows[i] = [rows[i][k]-mult*rows[j][k] for k in range(n+1)]
    ans = [row[-1] for row in rows]
    assert all(sum(F(a[i][j])*ans[j] for j in range(n))==F(b[i]) for i in range(n))
    return ans


def independent_resolvent(v, r):
    """Independent four-transient-state killed generator, not the closed formula."""
    u, v = hazards(v)
    r = F(r)
    if r < 0:
        raise ValueError('r must be nonnegative')
    states = [(z, f) for z in (0,1) for f in (0,1)]
    index = {state:i for i,state in enumerate(states)}
    q = [[F(0) for _ in states] for _ in states]
    b = [F(0) for _ in states]
    for i,(z,flag) in enumerate(states):
        h = u if z==0 else v
        q[i][i] -= h+1
        q[i][index[(1-z,1)]] += 1
        if flag:
            q[i][i] -= r
            q[i][index[(z,0)]] += r
        b[i] = h*flag
    return exact_linear_solve([[-x for x in row] for row in q],b)[index[(0,0)]]


def certified_probability_interval(vbounds, r):
    """Conservative exact interval: numerator and denominator increase with v>0."""
    lo, hi = vbounds
    r = F(r)
    if not (0 < lo <= hi and r >= 0):
        raise ValueError('invalid interval')
    numerator = lambda v: r*v*v+2*r*v+7*r+7*(v+1)**2
    denominator = lambda v: 7*(r+v+1)*(r*(v+1)+7*v+1)
    return numerator(lo)/denominator(hi), numerator(hi)/denominator(lo)


def certified_difference_interval(r):
    b0lo,b0hi=certified_probability_interval(V0,r)
    b1lo,b1hi=certified_probability_interval(V1,r)
    return b1lo-b0hi,b1hi-b0lo


class LeakyClockLatchTests(unittest.TestCase):
    def test_independent_generator(self):
        for v in (F(4),F(5),F(6281,1000),F(10128,1000)):
            for r in (F(0),F(1,3),F(1),F(2),F(10)):
                self.assertEqual(leaky_flag(v,r),independent_resolvent(v,r))

    def test_input_guards(self):
        with self.assertRaises(ValueError): leaky_flag(0,1)
        with self.assertRaises(ValueError): leaky_flag(5,-1)
        with self.assertRaises(ValueError): independent_resolvent(5,-1)
        with self.assertRaises(ValueError): source_contrast(-1,5,4)

    def test_leak_changes_flag(self):
        for v in (F(4),F(5),F(10)):
            self.assertTrue(leaky_flag(v,2) < leaky_flag(v,1) < leaky_flag(v,0))

    def test_sampler_source_and_clock_unchanged_by_leak(self):
        self.assertEqual(source_contrast(1,5,4),F(3,469))
        self.assertEqual(source_contrast(2,5,4),F(7,981))
        for v in (F(4),F(5),F(10)):
            u,_=hazards(v)
            self.assertEqual(v/(u+v+u*v),F(1,7))
        self.assertTrue(D1 > 0 and D2 > 0)

    def test_strict_exact_sign_reversal_for_r94_root(self):
        self.assertTrue(certified_difference_interval(0)[0] > 0)
        self.assertTrue(certified_difference_interval(1)[0] > 0)
        self.assertTrue(certified_difference_interval(2)[1] < 0)
        # IVT: for R94's fixed positive v0,v1, some r* in (1,2) makes B1=B0.

    def test_explicit_algebraic_blind_spot(self):
        # v0=5, v1=4: exact difference has a quadratic numerator.
        for r in (F(0),F(1),F(3,2),F(2),F(10)):
            delta = leaky_flag(4,r)-leaky_flag(5,r)
            self.assertEqual(delta,-(4*r*r+17*r-35)/(7*(r+5)*(r+6)*(5*r+29)))
        # Positive zero r* = (sqrt(849)-17)/8, since discriminant is 849.
        self.assertEqual(17*17+4*4*35,849)
        self.assertTrue(leaky_flag(4,1)>leaky_flag(5,1))
        self.assertTrue(leaky_flag(4,2)<leaky_flag(5,2))

    def test_zero_leak_reproduces_r94(self):
        for v in (F(4),F(5),F(10)):
            u,_=hazards(v)
            self.assertEqual(leaky_flag(v,0),1/(1+u))


if __name__ == '__main__':
    unittest.main(verbosity=2)
