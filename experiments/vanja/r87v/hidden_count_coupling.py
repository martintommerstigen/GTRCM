"""GTRCM R87V: higher-order source/clock dependence despite zero covariance.

Assumes R83V's unchanged reversible 32-state CTMC and R86V marked counts.
Exact Fraction calculations; no physical detector or fundamental law generated.
Run: python -m unittest -v experiments.vanja.r87v.hidden_count_coupling
"""
from fractions import Fraction as F
from math import factorial
import unittest

from experiments.vanja.r83v import reciprocal_witness_feedback as r83
from experiments.vanja.r86v import finite_clock_fluctuations as r86

N = len(r83.S)
PI = F(1, N)


def gate(a, state):
    k, c, m, r, w = state
    return F(a) * (1 + F(1, 2) * w * c * r)


def clock_map(state):
    k, c, m, r, w = state
    return (k, 1 - c, m ^ k, r, w)


def exact_gate_moments(a):
    h2 = sum((gate(a, s)**2 for s in r83.S), F(0)) * PI
    h_clock_h = sum((gate(a, s) * gate(a, clock_map(s))
                     for s in r83.S), F(0)) * PI
    return h2, h_clock_h


def taylor_factorial_coefficients(a, degree=7):
    """Coefficient of T^n/n! for E[(Nk)_2 Nc] and E[(Nk)_2].

    Tilted generator Q+u Bk+v Bc, retaining u^2 v. Exact arithmetic.
    """
    Q, _, edges = r86.marked_generator(a)
    out = {(0, 0): [PI] * N}
    ans = []
    for n in range(degree + 1):
        f21 = 2 * sum(out.get((2, 1), ()))
        f20 = 2 * sum(out.get((2, 0), ()))
        ans.append((f21, f20))
        if n == degree:
            break
        nxt = {}
        def add(key, j, v):
            if key not in nxt:
                nxt[key] = [F(0)] * N
            nxt[key][j] += v
        for (pu, pv), row in out.items():
            for i, val in enumerate(row):
                if not val:
                    continue
                for j in range(N):
                    if Q[i][j]:
                        add((pu, pv), j, val * Q[i][j])
                for ei, ej, rate, label in edges:
                    if ei != i:
                        continue
                    if label == 0 and pu < 2:
                        add((pu + 1, pv), ej, val * rate)
                    if label == 1 and pv < 1:
                        add((pu, pv + 1), ej, val * rate)
        out = nxt
    return tuple((n, f21 - (n * ans[n - 1][1] if n else 0))
                 for n, (f21, _) in enumerate(ans))


def uniformized_difference_bound(a, T=F(1, 10), terms=16):
    """Certify Cov((Nk)_2,Nc)<0 via a positive uniformization tail.

    Let L=6 dominate all total jump rates for a=1,2. The covariance is
    exp(-L*T) times [sum z^n/n! A_n - T sum z^n/n! B_n].
    A_n=E[(Nk)_2 Nc | n uniformization steps], B_n=E[(Nk)_2 | n].
    Since A_n <= (n)_3, the omitted A-tail is rigorously bounded.
    """
    if a not in (1, 2) or T <= 0 or terms < 5:
        raise ValueError('Certified for a=1,2, T>0, terms>=5')
    L = F(6)
    z = L * T
    if z >= terms - 1:
        raise ValueError('Increase terms for positive tail bound')
    Q, _, edges = r86.marked_generator(a)
    base = [[(F(int(i == j)) + Q[i][j] / L)
             for j in range(N)] for i in range(N)]
    assert all(min(row) >= 0 and sum(row) == 1 for row in base)
    out = {(0, 0): [PI] * N}
    acc = F(0)
    weight = F(1)
    for n in range(terms + 1):
        f21 = 2 * sum(out.get((2, 1), ()))
        f20 = 2 * sum(out.get((2, 0), ()))
        acc += weight * (f21 - T * f20)
        if n == terms:
            break
        nxt = {}
        def add(key, j, v):
            if key not in nxt:
                nxt[key] = [F(0)] * N
            nxt[key][j] += v
        for (pu, pv), row in out.items():
            for i, val in enumerate(row):
                if not val:
                    continue
                for j, prob in enumerate(base[i]):
                    if prob:
                        add((pu, pv), j, val * prob)
                for ei, ej, rate, label in edges:
                    if ei != i:
                        continue
                    if label == 0 and pu < 2:
                        add((pu + 1, pv), ej, val * rate / L)
                    if label == 1 and pv < 1:
                        add((pu, pv + 1), ej, val * rate / L)
        out = nxt
        weight *= z / F(n + 1)
    # For n>=terms+1: (n)_3 z^n/n! = z^3 z^(n-3)/(n-3)!.
    m = terms - 2
    tail_A = z**3 * z**m / factorial(m) / (1 - z / F(m + 1))
    return acc, tail_A, acc + tail_A


class HiddenCountCouplingTests(unittest.TestCase):
    def test_unmodified_reversible_generator(self):
        for a in (1, 2):
            Q, _, edges = r86.marked_generator(a)
            self.assertEqual(N, 32)
            self.assertTrue(all(sum(row) == 0 for row in Q))
            self.assertTrue(all(sum(Q[i][j] for i in range(N)) == 0
                                for j in range(N)))
            rates = {(i, j): rate for i, j, rate, _ in edges}
            self.assertTrue(all(rate == rates[j, i]
                                for (i, j), rate in rates.items()))

    def test_clock_permutation_and_gate_moments(self):
        for a in (1, 2):
            self.assertEqual(set(map(clock_map, r83.S)), set(r83.S))
            h2, hhC = exact_gate_moments(a)
            self.assertEqual(h2, F(37 * a * a, 32))
            self.assertEqual(hhC, F(9 * a * a, 8))
            self.assertEqual((hhC - h2) / 3, -F(a * a, 96))

    def test_exact_conditional_first_moment_gate(self):
        # pi Bc=pi, Bc 1=1, pi Q=0 are sufficient to show
        # E[Nk z**Nc]=mu_k*T*exp(T*(z-1)), for all T,z.
        for a in (1, 2):
            Q, h, edges = r86.marked_generator(a)
            clock_out = [F(0)] * N
            clock_in = [F(0)] * N
            for i, j, rate, label in edges:
                if label == 1:
                    clock_out[i] += rate
                    clock_in[j] += PI * rate
            self.assertEqual(clock_out, [F(1)] * N)
            self.assertEqual(clock_in, [PI] * N)
            self.assertTrue(all(sum(Q[i][j] for i in range(N)) == 0
                                for j in range(N)))
            self.assertEqual(sum((h[i][0] for i in range(N)), F(0)) * PI,
                             F(17*a, 16))

    def test_first_nonzero_mixed_factorial_covariance(self):
        for a in (1, 2):
            cs = dict(taylor_factorial_coefficients(a, degree=6))
            self.assertEqual([cs[n] for n in range(3)], [0, 0, 0])
            self.assertEqual(cs[3], -F(a*a, 16))
            self.assertEqual(cs[4], F(7*a*a, 16))
            self.assertEqual(cs[3] / factorial(3), -F(a*a, 96))

    def test_pairwise_zero_covariance_is_not_independence(self):
        for a in (1, 2):
            _, _, sigma, _, _ = r86.exact_fluctuations(a)
            self.assertEqual(sigma[0][1], 0)
            self.assertEqual(sigma[1][0], 0)
            # R86 also proves exact zero covariance at finite T.
            self.assertLess(dict(taylor_factorial_coefficients(a, 3))[3], 0)

    def test_finite_time_negative_with_rational_tail_certificate(self):
        for a in (1, 2):
            partial, tail, upper = uniformized_difference_bound(a)
            self.assertLess(partial, 0)
            self.assertGreater(tail, 0)
            self.assertLess(upper, 0)
            self.assertLess(tail, F(1, 10**10))


if __name__ == '__main__':
    unittest.main()
