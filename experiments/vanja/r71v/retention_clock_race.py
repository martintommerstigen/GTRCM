"""R71V: equal mean retention need not mean equal physical clock-race law.

Stdlib-only exact N=4 rational controls and finite-N birth-death Laplace
transforms. Imported CTMC/clock/preparation/latch: DER/NEG, not P0-GEN.
"""
import math
import unittest
from fractions import Fraction as F


def weights(n, beta_j):
    if n < 2 or beta_j < 0:
        raise ValueError("invalid size/coupling")
    return [math.comb(n, k) * math.exp(-beta_j * k * (n-k) / n)
            for k in range(n + 1)]


def rates(n, k, beta_j, edge_factors=None):
    if n < 2 or not 0 <= k <= n or beta_j < 0:
        raise ValueError("invalid state")
    if edge_factors is not None and (len(edge_factors) != n or
                                     any(a <= 0 for a in edge_factors)):
        raise ValueError("positive factor required for each edge")
    e = lambda j: beta_j * j * (n-j) / n
    up = ((n-k) * math.exp(-max(0.0, e(k+1)-e(k))) if k < n else 0.0)
    down = (k * math.exp(-max(0.0, e(k-1)-e(k))) if k > 0 else 0.0)
    if edge_factors is not None:
        if k < n:
            up *= edge_factors[k]
        if k > 0:
            down *= edge_factors[k-1]
    return up, down


def mean_hit_center(n, beta_j, edge_factors=None):
    if n < 2 or n % 2:
        raise ValueError("even n >=2 required")
    w = weights(n, beta_j)
    prefix = 0.0
    terms = []
    for i in range(n//2):
        prefix += w[i]
        up, _ = rates(n, i, beta_j, edge_factors)
        terms.append(prefix/(up*w[i]))
    return math.fsum(terms)


def loss_before_clock(n, beta_j, nu, edge_factors=None):
    """E_0[exp(-nu*T_m)]; independent symmetric clock's FIRST flip.

    Solves the backward killed-chain equation by Thomas elimination.
    This is a first-event probability, not a durable physical latch.
    """
    if n < 2 or n % 2 or nu < 0:
        raise ValueError("even n >=2 and nu>=0 required")
    m = n//2
    diag, upper, lower, rhs = [], [], [], []
    for k in range(m):
        up, down = rates(n, k, beta_j, edge_factors)
        diag.append(up+down+nu)
        lower.append(-down)
        upper.append(-up if k < m-1 else 0.0)
        rhs.append(up if k == m-1 else 0.0)
    for k in range(1,m):
        f = lower[k]/diag[k-1]
        diag[k] -= f*upper[k-1]
        rhs[k] -= f*rhs[k-1]
    sol = [0.0]*m
    sol[-1] = rhs[-1]/diag[-1]
    for k in range(m-2,-1,-1):
        sol[k] = (rhs[k]-upper[k]*sol[k+1])/diag[k]
    return sol[0]


def n4_rates(variant):
    """N=4, betaJ=0; the second model preserves mean but not kinetics."""
    if variant == "A":
        return F(4), F(3), F(1)  # lambda0, lambda1, mu1
    if variant == "B":
        return F(8), F(30,13), F(2)
    raise ValueError("unknown model")


def n4_laplace(variant, nu):
    """Exact E[e^-nu T_2] for N=4; rational when nu is rational."""
    a, b, d = n4_rates(variant)
    nu = F(nu)
    return a*b/(nu*nu+nu*(a+b+d)+a*b)


def n4_moments(variant):
    a, b, d = n4_rates(variant)
    mean = (a+b+d)/(a*b)
    second = 2*((a+b+d)**2-a*b)/(a*b)**2
    return mean, second-mean**2


def n4_survival(variant, t):
    """Exact phase-type form evaluated in floating point, S(t)=P(T>t)."""
    if t < 0:
        raise ValueError("negative duration")
    a, b, d = map(float, n4_rates(variant))
    summ = a+b+d
    low = (summ-math.sqrt(summ*summ-4*a*b))/2
    high = (summ+math.sqrt(summ*summ-4*a*b))/2
    return (high*math.exp(-low*t)-low*math.exp(-high*t))/(high-low)


def n4_quantile(variant, loss_probability):
    """Time at which probability of first loss is loss_probability."""
    if not 0 < loss_probability < 1:
        raise ValueError("probability strictly between 0 and 1 required")
    target = 1-loss_probability
    lo, hi = 0.0, 1.0
    while n4_survival(variant,hi) > target:
        hi *= 2
    for _ in range(70):
        mid = (lo+hi)/2
        if n4_survival(variant,mid) > target:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


class R71VTests(unittest.TestCase):
    def test_exact_equal_means_but_different_variances(self):
        self.assertEqual(n4_moments("A"), (F(2,3), F(5,18)))
        self.assertEqual(n4_moments("B"), (F(2,3), F(121,360)))

    def test_exact_clock_race_probability(self):
        self.assertEqual(n4_laplace("A",1), F(4,7))
        self.assertEqual(n4_laplace("B",1), F(240,413))
        self.assertEqual(n4_laplace("B",1)-n4_laplace("A",1),F(28,2891))

    def test_general_backward_solver_matches_exact_rational(self):
        a = [1.0]*4
        b = [2.0,10/13,1.0,1.0]
        for nu in (0.0,0.1,1.0,3.0):
            self.assertAlmostEqual(loss_before_clock(4,0,nu,a),float(n4_laplace("A",F(str(nu)))),places=12)
            self.assertAlmostEqual(loss_before_clock(4,0,nu,b),float(n4_laplace("B",F(str(nu)))),places=12)

    def test_survival_crossing_and_same_area(self):
        self.assertGreater(n4_survival("A",0.25),n4_survival("B",0.25))
        self.assertLess(n4_survival("A",2),n4_survival("B",2))
        self.assertAlmostEqual(n4_survival("A",0),1.0)
        self.assertAlmostEqual(n4_survival("B",0),1.0)

    def test_quantiles_distinguish_same_mean(self):
        for p in (0.1,0.5,0.9):
            for v in ("A","B"):
                q = n4_quantile(v,p)
                self.assertAlmostEqual(n4_survival(v,q),1-p,places=12)
        self.assertGreater(n4_quantile("A",0.5),n4_quantile("B",0.5))
        self.assertLess(n4_quantile("A",0.9),n4_quantile("B",0.9))

    def test_same_equilibrium_and_detailed_balance(self):
        n = 4
        w = weights(n,0)
        for factors in ([1.0]*n,[2.0,10/13,1.0,1.0]):
            for k in range(n):
                self.assertAlmostEqual(w[k]*rates(n,k,0,factors)[0],
                                       w[k+1]*rates(n,k+1,0,factors)[1])
        self.assertEqual(w,[1,4,6,4,1])

    def test_common_rate_and_clock_rescaling_is_gauge(self):
        n, beta_j, nu = 8, 4, 0.5
        base = loss_before_clock(n,beta_j,nu)
        for c in (0.2,3.0,17.0):
            self.assertAlmostEqual(loss_before_clock(n,beta_j,c*nu,[c]*n),base,places=12)
            self.assertAlmostEqual(mean_hit_center(n,beta_j,[c]*n),
                                   mean_hit_center(n,beta_j)/c,places=11)

    def test_clock_rate_is_assumed_and_matters(self):
        n, beta_j = 8, 4
        self.assertAlmostEqual(loss_before_clock(n,beta_j,0),1.0,places=12)
        self.assertGreater(loss_before_clock(n,beta_j,0.1),
                           loss_before_clock(n,beta_j,1))
        self.assertGreater(loss_before_clock(n,beta_j,1),
                           loss_before_clock(n,beta_j,10))

    def test_laplace_small_nu_slope_is_mean(self):
        n, beta_j, eps = 8, 4, 1e-7
        approx = (1-loss_before_clock(n,beta_j,eps))/eps
        self.assertAlmostEqual(approx,mean_hit_center(n,beta_j),delta=1e-3)

    def test_r70_quantitative_continuity(self):
        n, beta_j = 24, 4
        base = mean_hit_center(n,beta_j)
        factors = [1.0]*n
        factors[n//2-1] = 100.0
        self.assertAlmostEqual(base,6148.1861,delta=0.001)
        self.assertAlmostEqual(mean_hit_center(n,beta_j,factors),4708.0730,delta=0.001)
        self.assertNotAlmostEqual(loss_before_clock(n,beta_j,1/base),
                                  loss_before_clock(n,beta_j,1/base,factors),places=5)

    def test_not_permanent_or_fundamental(self):
        for v in ("A","B"):
            self.assertGreater(n4_survival(v,0.25),0)
            self.assertLess(n4_survival(v,20),1e-12)
        self.assertEqual(n4_laplace("A",0),1)
        self.assertEqual(n4_laplace("B",0),1)


if __name__ == "__main__":
    print("R71V: exact N=4 mean/variance/clock-race and quantiles")
    for v in ("A","B"):
        print(v,"mean",n4_moments(v)[0],"variance",n4_moments(v)[1],
              "P(loss before clock)",n4_laplace(v,1),
              "median",f"{n4_quantile(v,.5):.9f}",
              "90%-loss quantile",f"{n4_quantile(v,.9):.9f}")
    unittest.main(verbosity=2)
