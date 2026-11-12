"""R79V rational interval certificate for finite-time readout alias.

Uses positive uniformization terms, exact Fraction stochastic matrices,
Taylor alternating rational bounds for exp(-z), and a Poisson-tail bound.
Proves existence (not uniqueness) of a blind time by continuity.
"""
from fractions import Fraction as F
import unittest
from readout_information_gate import edges, STATES


def exp_neg_bounds(z, order=140):
    """Exact rational enclosure for exp(-z), z>0; Taylor remainder sign."""
    term = F(1)
    total = term
    upper = lower = None
    for n in range(1, order+2):
        term *= -z/n
        total += term
        if n == order:
            upper = total
        if n == order+1:
            lower = total
    if not 0 < lower < upper:
        raise ValueError('insufficient exponential Taylor order')
    return lower, upper


def readout_bounds(a, t, m0, *, order=110):
    """Exact enclosure for full 16-state readout probability at rational t."""
    t = F(t)
    if t < 0:
        raise ValueError('negative time')
    q = edges(a, 1, 1)
    lam = F(4)  # valid uniformization rate for a=1 and a=2
    if max(sum(row.values()) for row in q.values()) > lam:
        raise ValueError('uniformization rate too small')
    z = lam*t
    if z >= order+2:
        raise ValueError('Poisson tail geometric bound unavailable')
    p = {s:(F(1,4) if s[2] == m0 and s[3] == 0 else F(0))
         for s in STATES}
    weight, positive_sum = F(1), F(0)
    for n in range(order+1):
        positive_sum += weight*sum(p[s] for s in STATES if s[3] == 1)
        nxt = {s:p[s]*(1-sum(q[s].values())/lam) for s in STATES}
        for s,row in q.items():
            for y,rate in row.items():
                nxt[y] += p[s]*rate/lam
        p = nxt
        weight *= z/(n+1)
    lo_exp, hi_exp = exp_neg_bounds(z)
    # Tail sum <= first omitted term/(1-z/(order+2)); exp(-z)<=1.
    tail = weight/(1-z/F(order+2))
    return lo_exp*positive_sum, hi_exp*positive_sum+tail


def contrast_bounds(t, m0):
    lo1,hi1 = readout_bounds(1,t,m0)
    lo2,hi2 = readout_bounds(2,t,m0)
    return lo2-hi1,hi2-lo1


def certified_blind_bracket(steps=35):
    """Every midpoint sign is certified by rational interval bounds."""
    lo,hi=F(47,10),F(24,5)
    assert contrast_bounds(lo,1)[1]<0
    assert contrast_bounds(hi,1)[0]>0
    for _ in range(steps):
        mid=(lo+hi)/2
        a,b=contrast_bounds(mid,1)
        if b<0:
            lo=mid
        elif a>0:
            hi=mid
        else:
            raise AssertionError('interval does not resolve sign')
    return lo,hi


class CertifiedBlindTimeTests(unittest.TestCase):
    def test_exact_interval_signs(self):
        a,b=contrast_bounds(F(47,10),1)
        c,d=contrast_bounds(F(24,5),1)
        self.assertLess(b,0)
        self.assertGreater(c,0)
        self.assertLess(b-a,F(1,10**30))
        self.assertLess(d-c,F(1,10**30))

    def test_exists_blind_time_but_other_preparation_distinguishes(self):
        lo,hi=certified_blind_bracket()
        self.assertLess(hi-lo,F(1,10**10))
        # |d P(r=1)/dt| <= d=1 for each law, so |delta'(t)|<=2.
        # The m0=0 difference remains positive throughout [lo,hi].
        d_lo,d_hi=contrast_bounds(lo,0)
        self.assertGreater(d_lo-2*(hi-lo),F(18,1000))
        self.assertLess(hi,F(24,5))
        self.assertGreater(lo,F(47,10))


if __name__=='__main__':
    unittest.main(verbosity=2)
