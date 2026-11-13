"""R86V: exact stationary count fluctuations of the unchanged R83V CTMC.

Standard library only. Conditional model mathematics, NOT a physical recorder.
Run: python3 -m unittest -v experiments.vanja.r86v.finite_clock_fluctuations
"""
from fractions import Fraction as F
from math import sqrt
import unittest
from experiments.vanja.r83v import reciprocal_witness_feedback as r83

N = len(r83.S)
PI = F(1, N)


def marked_generator(a):
    """Generator Q, source and clock intensity columns, and edge labels."""
    if a not in (1, 2):
        raise ValueError("Only certified rates a=1,2")
    Q = [[F(0) for _ in range(N)] for _ in range(N)]
    h = [[F(0), F(0)] for _ in range(N)]
    edges = []
    for i, s in enumerate(r83.S):
        for dst, rate in r83.transitions(s, a):
            j = r83.INDEX[dst]
            label = 0 if dst[0] != s[0] else 1 if dst[1] != s[1] else -1
            Q[i][j] += rate
            Q[i][i] -= rate
            if label >= 0:
                h[i][label] += rate
            edges.append((i, j, rate, label))
    return Q, h, edges


def solve_poisson(Q, h, mu):
    """Solve Q u=mu-h, with sum_i u_i=0, by exact rational elimination."""
    A = [[Q[i][j] for j in range(N)] + [mu-h[i]] for i in range(N)]
    A[-1] = [F(1)]*N + [F(0)]
    for j in range(N):
        pivot = next((i for i in range(j, N) if A[i][j]), None)
        if pivot is None:
            raise ValueError("Non-ergodic generator")
        A[j], A[pivot] = A[pivot], A[j]
        d = A[j][j]
        A[j] = [v/d for v in A[j]]
        for i in range(j+1, N):
            d = A[i][j]
            if d:
                A[i] = [v-d*w for v, w in zip(A[i], A[j])]
    u = [F(0)]*N
    for j in reversed(range(N)):
        u[j] = A[j][-1]-sum(A[j][k]*u[k] for k in range(j+1, N))
    assert sum(u) == 0
    assert all(sum(Q[i][j]*u[j] for j in range(N)) == mu-h[i]
               for i in range(N))
    return u


def exact_fluctuations(a):
    Q, h, edges = marked_generator(a)
    mu_k = sum((v[0] for v in h), F(0))*PI
    mu_c = sum((v[1] for v in h), F(0))*PI
    u_k = solve_poisson(Q, [v[0] for v in h], mu_k)
    u_c = solve_poisson(Q, [v[1] for v in h], mu_c)
    sigma = [[F(0), F(0)], [F(0), F(0)]]
    for i, j, rate, label in edges:
        inc = [F(int(label == p)) + u[j]-u[i]
               for p, u in enumerate((u_k, u_c))]
        for p in (0, 1):
            for q in (0, 1):
                sigma[p][q] += PI*rate*inc[p]*inc[q]
    cov_int = sum(((h[i][0]-mu_k)*u_k[i] for i in range(N)), F(0))*PI
    # Reversible jump gate: source event Palm measure equals pi*h_k.
    assert sigma[0][0] == mu_k + 2*cov_int
    # Constant-rate clock, reversible permutation of uniform pi.
    assert mu_c == 1 and sigma[0][1] == sigma[1][0] == 0
    assert sigma[1][1] == 1 and all(x == 0 for x in u_c)
    ratio_var = sigma[0][0] + mu_k*mu_k
    return mu_k, mu_c, sigma, cov_int, ratio_var


class FiniteClockFluctuationTests(unittest.TestCase):
    def test_original_model_is_unchanged_and_reversible(self):
        for a in (1, 2):
            Q, _, edges = marked_generator(a)
            self.assertTrue(all(sum(row) == 0 for row in Q))
            self.assertTrue(all(sum(Q[i][j] for i in range(N)) == 0
                                for j in range(N)))
            rates = {(i,j):v for i,j,v,_ in edges}
            self.assertTrue(all(v == rates[j,i] for (i,j),v in rates.items()))

    def test_exact_gate_variance_and_small_time_dispersion(self):
        for a in (1, 2):
            _, h, _ = marked_generator(a)
            mean = sum((v[0] for v in h), F(0))*PI
            var = sum(((v[0]-mean)**2 for v in h), F(0))*PI
            self.assertEqual(mean, F(17*a,16))
            self.assertEqual(var, F(7*a*a,256))
            # Var N_k(T) = mean*T + Var_pi(h_k)*T^2 + O(T^3).

    def test_exact_asymptotic_source_variance(self):
        expected = {1:F(16858138507,15273815104),
                    2:F(1205902426597,527815947392)}
        for a in (1, 2):
            mean, _, sig, cov, _ = exact_fluctuations(a)
            self.assertEqual(sig[0][0], expected[a])
            self.assertEqual(sig[0][0], mean + 2*cov)
            self.assertGreater(cov, 0)

    def test_clock_poisson_and_exact_zero_cross_covariance(self):
        for a in (1, 2):
            Q, h, edges = marked_generator(a)
            self.assertTrue(all(v[1] == 1 for v in h))
            # Post-clock-event pi is pi: the clock map is a permutation.
            arrivals = [sum((rate for i,j,rate,label in edges
                            if label == 1 and j == target), F(0))*PI
                        for target in range(N)]
            self.assertTrue(all(x == PI for x in arrivals))
            _, _, sig, _, _ = exact_fluctuations(a)
            self.assertEqual(sig[1][1], 1)
            self.assertEqual(sig[0][1], 0)

    def test_clock_relative_estimator_variance(self):
        expected = {1:F(136403375357,61095260416),
                    2:F(3589321314039,527815947392)}
        for a in (1, 2):
            mu, _, _, _, vr = exact_fluctuations(a)
            self.assertEqual(vr, expected[a])
            self.assertGreater(vr, mu*mu)
            self.assertGreater(sqrt(float(vr)), 0)

    def test_ratio_information_gap_to_ideal_full_path(self):
        for a in (1, 2):
            mu, _, _, _, vr = exact_fluctuations(a)
            # a_hat=(16/17)*N_source/N_clock; delta-method limit.
            estimator_var = F(256, 289)*vr
            # R85 full time-marked path Fisher: I_T=17*T/(16*a).
            full_path_cr = F(16*a, 17)
            self.assertGreater(estimator_var, full_path_cr)
            self.assertEqual(mu, F(17*a, 16))
            self.assertEqual(full_path_cr/estimator_var,
                             {1:F(64913714192,136403375357),
                              2:F(1121608888208,3589321314039)}[a])


if __name__ == '__main__':
    for a in (1,2):
        mk, mc, sigma, cov, vr = exact_fluctuations(a)
        print('a',a,'mean source',mk,'source variance rate',sigma[0][0],
              'clock covariance',sigma[0][1], 'ratio variance*T',vr)
    unittest.main()
