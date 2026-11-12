"""R70V: reversible finite register with exponentially long mean basin escape.

Stdlib only. This is an effective continuous-time Markov model with an
IMPORTED bath/temperature, not a P0 -> thermodynamics derivation.
"""
import math
import unittest


def energy(n, k, coupling=1.0):
    if n < 2 or not 0 <= k <= n or coupling <= 0:
        raise ValueError("invalid n, k or coupling")
    return coupling * k * (n - k) / n


def weights(n, beta_j):
    if n < 2 or beta_j < 0:
        raise ValueError("invalid n or inverse-temperature coupling")
    return [math.comb(n, k) * math.exp(-beta_j * k * (n-k)/n)
            for k in range(n + 1)]


def rates(n, k, beta_j, edge_factors=None):
    """Single-spin Metropolis flips, each spin has unit proposal rate."""
    if n < 2 or not 0 <= k <= n or beta_j < 0:
        raise ValueError("invalid input")
    def scaled_e(j):
        return j * (n-j)/n
    up = (n-k) * math.exp(-beta_j * max(0.0, scaled_e(k+1)-scaled_e(k))) if k < n else 0.0
    down = k * math.exp(-beta_j * max(0.0, scaled_e(k-1)-scaled_e(k))) if k > 0 else 0.0
    if edge_factors is not None:
        if len(edge_factors) != n or any(a <= 0 for a in edge_factors):
            raise ValueError("each edge factor must be positive")
        if k < n:
            up *= edge_factors[k]
        if k > 0:
            down *= edge_factors[k-1]
    return up, down


def mean_hit_center(n, beta_j, edge_factors=None):
    """Exact birth-death mean first passage E_0[T_{n/2}], even n."""
    if n % 2 or n < 2:
        raise ValueError("n must be even >=2")
    w = weights(n, beta_j)
    prefix = 0.0
    terms = []
    for i in range(n // 2):
        prefix += w[i]
        up, _ = rates(n, i, beta_j, edge_factors)
        terms.append(prefix / (up * w[i]))
    return math.fsum(terms)


def rigorous_lower_bound(n, beta_j):
    """From the last conductance, using binom(n,m-1) <= 2**n."""
    if n % 2 or n < 2 or beta_j < 0:
        raise ValueError("invalid input")
    return math.exp(n * (beta_j / 4 - math.log(2))) / (n // 2 + 1)


def solve_hitting_recursion(n, beta_j, edge_factors=None):
    """Independent small-n tridiagonal recurrence using forward differences.

    From -1=lambda_k(t_{k+1}-t_k)+mu_k(t_{k-1}-t_k),
    with t_m=0, mu_0=0. d_0=t_0-t_1=1/lambda_0,
    d_k=(1+mu_k*d_{k-1})/lambda_k.
    """
    if n % 2 or n < 2:
        raise ValueError("even n required")
    d = 0.0
    increments = []
    for k in range(n // 2):
        up, down = rates(n, k, beta_j, edge_factors)
        d = (1 + down * d) / up
        increments.append(d)
    return math.fsum(increments)


class R70VTests(unittest.TestCase):
    def test_energy_symmetric_wells_and_center_barrier(self):
        for n in (8, 20, 40):
            self.assertEqual(energy(n, 0), energy(n, n))
            self.assertEqual(energy(n, n // 2), n / 4)
            self.assertTrue(all(energy(n, k) == energy(n, n-k) for k in range(n+1)))

    def test_detailed_balance_every_edge(self):
        for n in (6, 12, 20):
            for bj in (0.0, 1.0, 4.0, 8.0):
                w = weights(n, bj)
                for k in range(n):
                    forward = w[k] * rates(n, k, bj)[0]
                    backward = w[k+1] * rates(n, k+1, bj)[1]
                    self.assertAlmostEqual(forward, backward, delta=1e-10 * max(1,forward,backward))

    def test_stationary_zero_net_current(self):
        n, bj = 20, 4.0
        w = weights(n, bj)
        z = sum(w)
        currents = [(w[k]*rates(n,k,bj)[0]-w[k+1]*rates(n,k+1,bj)[1])/z
                    for k in range(n)]
        self.assertLess(max(abs(j) for j in currents), 1e-13)

    def test_two_independent_mean_hitting_derivations(self):
        for n in (4, 8, 12, 20):
            for bj in (0, 2, 4):
                self.assertAlmostEqual(mean_hit_center(n,bj), solve_hitting_recursion(n,bj),
                                       delta=1e-9 * mean_hit_center(n,bj))

    def test_exponential_lower_bound(self):
        for n in (8, 16, 24, 32, 48, 64):
            self.assertGreaterEqual(mean_hit_center(n,4), rigorous_lower_bound(n,4))
        self.assertGreater(4/4 - math.log(2), 0)

    def test_wells_symmetric_and_return_possible(self):
        n, bj = 20, 4.0
        w = weights(n,bj)
        self.assertAlmostEqual(w[0],w[-1])
        for k in range(n):
            self.assertGreater(rates(n,k,bj)[0],0)
            self.assertGreater(rates(n,k+1,bj)[1],0)
        self.assertEqual(rates(n,0,bj)[1],0)
        self.assertEqual(rates(n,n,bj)[0],0)

    def test_kinetic_alias_same_equilibrium_different_dynamics(self):
        n, bj = 24, 4.0
        base = mean_hit_center(n,bj)
        factors = [1.0]*n
        factors[n//2-1] = 100.0
        faster = mean_hit_center(n,bj,factors)
        self.assertLess(faster,base)
        self.assertGreater(faster,0)
        self.assertAlmostEqual(faster,solve_hitting_recursion(n,bj,factors),
                               delta=1e-9*faster)
        w = weights(n,bj)
        for k in range(n):
            left = w[k]*rates(n,k,bj,factors)[0]
            right = w[k+1]*rates(n,k+1,bj,factors)[1]
            self.assertAlmostEqual(left,right,delta=1e-10*max(1,left,right))
        uniform = [5.0]*n
        self.assertAlmostEqual(mean_hit_center(n,bj,uniform),base/5,
                               delta=1e-9*base)
        self.assertNotAlmostEqual(faster,base/100,delta=0.001*base)

    def test_high_temperature_negative_control(self):
        n = 20
        w = weights(n,0)
        self.assertGreater(w[n//2],w[0])
        self.assertLess(mean_hit_center(n,0),mean_hit_center(n,4))

    def test_no_false_claim_of_thermodynamic_irreversibility(self):
        n, bj = 24, 4
        w = weights(n,bj)
        self.assertAlmostEqual(w[0],w[n])
        self.assertGreater(mean_hit_center(n,bj),rigorous_lower_bound(n,bj))


if __name__ == '__main__':
    print('n betaJ=4 exact mean first passage 0 -> n/2 and proven lower bound')
    for n in (8,16,24,32,48,64):
        print(n, f'{mean_hit_center(n,4):.8g}', f'{rigorous_lower_bound(n,4):.8g}')
    unittest.main(verbosity=2)
