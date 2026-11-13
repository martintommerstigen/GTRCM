"""GTRCM R88V: detector-created mixed cumulant alias, exact rational controls.

A finite reversible noisy clock-parity register changes the source hazard.
Its stationary source/clock count statistics match R83V/R87V through fourth
order of K21, despite independent source/clock counts without detector feedback.
This is a conditional countermodel, NOT generated fundamental physics.
"""
from fractions import Fraction as F
from itertools import product
from math import factorial, exp
import unittest


def detector_events(s, a, feedback=True):
    """(k,c,pk,pc): reciprocal event marks, noisy memory, source feedback."""
    k, c, pk, pc = s
    h = F(a) * (F(15 + 4 * pc, 16) if feedback else F(1))
    return (((1-k, c, 1-pk, pc), h, 0),
            ((k, 1-c, pk, 1-pc), F(1), 1),
            ((k, c, 1-pk, pc), F(1), -1),
            ((k, c, pk, 1-pc), F(3, 4), -1))


def r83_events(s, a):
    """Original R83V source/clock/SWAP/gated-witness rates, independent copy."""
    k, c, m, r, w = s
    out = [((1-k, c, m, r, w), F(a) * (1 + F(1, 2)*w*c*r), 0),
           ((k, 1-c, m ^ k, r, w), F(1), 1)]
    if m != r:
        out.append(((k, c, r, m, w), F(1), -1))
    if c == r == 1:
        out.append(((k, c, m, r, 1-w), F(1), -1))
    return tuple(out)


def generator(states, event_fn):
    ix = {s: i for i, s in enumerate(states)}
    n = len(states)
    Q = [[F(0) for _ in states] for _ in states]
    marked = []
    for i, s in enumerate(states):
        for dst, rate, label in event_fn(s):
            j = ix[dst]
            Q[i][j] += rate
            Q[i][i] -= rate
            marked.append((i, j, rate, label))
    return Q, marked


def factorial_covariance_derivatives(states, event_fn, degree=4):
    """K21^(n)(0), where K21=Cov((Nk)_2,Nc), via Q+uBk+vBc."""
    Q, edges = generator(states, event_fn)
    n = len(states)
    out = {(0, 0): [F(1, n)] * n}
    moments = []
    for order in range(degree + 1):
        f21 = 2 * sum(out.get((2, 1), ()))
        f20 = 2 * sum(out.get((2, 0), ()))
        moments.append((f21, f20))
        if order == degree:
            break
        nxt = {}
        def add(key, j, value):
            if key not in nxt:
                nxt[key] = [F(0)] * n
            nxt[key][j] += value
        for (u, v), row in out.items():
            for i, weight in enumerate(row):
                if not weight:
                    continue
                for j, qij in enumerate(Q[i]):
                    if qij:
                        add((u, v), j, weight*qij)
                for ei, ej, rate, label in edges:
                    if ei != i:
                        continue
                    if label == 0 and u < 2:
                        add((u+1, v), ej, weight*rate)
                    if label == 1 and v < 1:
                        add((u, v+1), ej, weight*rate)
        out = nxt
    return tuple(f21 - (order*moments[order-1][1] if order else 0)
                 for order, (f21, _) in enumerate(moments))


def detector_k21_taylor(a, degree=4):
    """Exact coefficients of T^n with pc noise rate 3/4."""
    beta = F(7, 2)  # 2*(clock rate 1 + independent pc noise 3/4)
    return tuple(F(0) if n < 3 else
                 -F(a*a, 16)*(-beta)**(n-3) /
                 (factorial(n-3)*(n-1)*n)
                 for n in range(degree+1))


def detector_k21(a, T):
    beta = 3.5
    return -(a*a/16) * (beta*T-2+(beta*T+2)*exp(-beta*T))/beta**3


def exp_minus_bounds(z, even_terms=28):
    """Exact alternating enclosure for e^-z with 0<z<1."""
    assert F(0) < z < F(1) and even_terms % 2 == 0
    term = total = F(1)
    high = low = None
    for n in range(1, even_terms+2):
        term *= -z/F(n)
        total += term
        if n == even_terms:
            high = total
        if n == even_terms+1:
            low = total
    assert F(0) < low < high
    return low, high


def certified_k21_interval(states, event_fn, T=F(1, 10), terms=16):
    """Rigorous K21 interval via uniformization and positive factorial tails.

    Each uniformization step has at most one marked event; therefore
    E[(Nk)_2 Nc|n steps] <= (n)_3, E[(Nk)_2|n steps] <= (n)_2.
    """
    Q, edges = generator(states, event_fn)
    nstates = len(states)
    L = F(6)
    z = L*T
    assert z < 1 and terms >= 6
    P = [[F(int(i == j)) + Q[i][j]/L for j in range(nstates)]
         for i in range(nstates)]
    assert all(min(row) >= 0 and sum(row) == 1 for row in P)
    out = {(0, 0): [F(1, nstates)]*nstates}
    weight = F(1)
    acc = F(0)
    for order in range(terms+1):
        f21 = 2*sum(out.get((2, 1), ()))
        f20 = 2*sum(out.get((2, 0), ()))
        acc += weight*(f21-T*f20)
        if order == terms:
            break
        nxt = {}
        def add(key, j, value):
            if key not in nxt:
                nxt[key] = [F(0)]*nstates
            nxt[key][j] += value
        for (u, v), row in out.items():
            for i, val in enumerate(row):
                if not val:
                    continue
                for j, pij in enumerate(P[i]):
                    if pij:
                        add((u, v), j, val*pij)
                for ei, ej, rate, label in edges:
                    if ei != i:
                        continue
                    if label == 0 and u < 2:
                        add((u+1, v), ej, val*rate/L)
                    if label == 1 and v < 1:
                        add((u, v+1), ej, val*rate/L)
        out = nxt
        weight *= z/F(order+1)
    tail_A = z**3 * z**(terms-2)/factorial(terms-2) / (1-z/F(terms-1))
    tail_B = z**2 * z**(terms-1)/factorial(terms-1) / (1-z/F(terms))
    elo, ehi = exp_minus_bounds(z)
    prelo, prehi = acc-T*tail_B, acc+tail_A
    assert prelo < prehi < 0
    return ehi*prelo, elo*prehi


class DetectorAliasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.small = tuple(product((0, 1), repeat=4))
        cls.original = tuple(product((0, 1), repeat=5))

    def test_reversible_stationary_uniform(self):
        for a in (1, 2):
            Q, edges = generator(self.small, lambda s: detector_events(s, a))
            self.assertTrue(all(sum(row) == 0 for row in Q))
            self.assertTrue(all(sum(Q[i][j] for i in range(16)) == 0 for j in range(16)))
            rates = {(i,j):rate for i,j,rate,_ in edges}
            self.assertTrue(all(rate == rates[j,i] for (i,j),rate in rates.items()))

    def test_independent_bare_source_clock_control(self):
        for a in (1, 2):
            coeff = factorial_covariance_derivatives(
                self.small, lambda s: detector_events(s, a, feedback=False), 4)
            self.assertEqual(coeff, (0, 0, 0, 0, 0))

    def test_matching_stationary_means_and_zero_covariance(self):
        for a in (1, 2):
            h0, h1 = F(15*a, 16), F(19*a, 16)
            self.assertEqual((h0+h1)/2, F(17*a, 16))
            self.assertEqual(h1-h0, F(a, 4))
            # pi Bc=pi and Bc*1=1 imply E[Nk z^Nc]=mu*T*e^(T(z-1)).
            Q, edges = generator(self.small, lambda s: detector_events(s, a))
            clock_out = [F(0)]*16
            clock_in = [F(0)]*16
            source_out = [F(0)]*16
            for i,j,rate,label in edges:
                if label == 1:
                    clock_out[i] += rate
                    clock_in[j] += rate/F(16)
                if label == 0:
                    source_out[i] += rate
            self.assertEqual(clock_out, [F(1)]*16)
            self.assertEqual(clock_in, [F(1,16)]*16)
            self.assertEqual(sum(source_out)/16, F(17*a,16))

    def test_exact_third_order_alias(self):
        for a in (1, 2):
            small = factorial_covariance_derivatives(
                self.small, lambda s: detector_events(s, a), 4)
            original = factorial_covariance_derivatives(
                self.original, lambda s: r83_events(s, a), 4)
            self.assertEqual(small[:3], (0, 0, 0))
            self.assertEqual(original[:3], (0, 0, 0))
            self.assertEqual(small[3], -F(a*a, 16))
            self.assertEqual(original[3], small[3])
            self.assertEqual(small[3]/factorial(3), -F(a*a, 96))

    def test_fourth_order_also_matches_but_fifth_separates(self):
        for a in (1, 2):
            small = factorial_covariance_derivatives(
                self.small, lambda s: detector_events(s, a), 5)
            original = factorial_covariance_derivatives(
                self.original, lambda s: r83_events(s, a), 5)
            self.assertEqual(small[4], F(7*a*a, 16))
            self.assertEqual(original[4], small[4])
            self.assertEqual(small[5]/factorial(5), -F(49*a*a, 2560))
            self.assertEqual(original[5]/factorial(5), -F(a*a, 48))
            self.assertEqual((original[5]-small[5])/factorial(5), -F(13*a*a, 7680))

    def test_closed_form_matches_generator_series(self):
        for a in (1, 2):
            derivatives = factorial_covariance_derivatives(
                self.small, lambda s: detector_events(s, a), 6)
            analytic = detector_k21_taylor(a, 6)
            self.assertEqual(tuple(derivatives[n]/factorial(n) for n in range(7)), analytic)
            self.assertLess(detector_k21(a, 0.1), 0)

    def test_finite_time_exact_separation_from_r87(self):
        for a in (1, 2):
            d_lo, d_hi = certified_k21_interval(
                self.small, lambda s: detector_events(s, a))
            r_lo, r_hi = certified_k21_interval(
                self.original, lambda s: r83_events(s, a))
            self.assertLess(r_hi, d_lo)
            self.assertLess(d_hi, 0)
            self.assertLess(d_hi-d_lo, F(1, 10**12))
            self.assertLess(r_hi-r_lo, F(1, 10**12))
            self.assertLessEqual(float(d_lo), detector_k21(a, .1))
            self.assertGreaterEqual(float(d_hi), detector_k21(a, .1))
            print('a',a,'detector',float((d_lo+d_hi)/2),
                  'R87',float((r_lo+r_hi)/2),'gap',float(d_lo-r_hi))

    def test_independent_noise_breaks_endpoint_parity_and_chain_is_connected(self):
        for a in (1, 2):
            start = self.small[0]
            reached = {start}
            queue = [start]
            while queue:
                for dst, rate, label in detector_events(queue.pop(), a):
                    if dst not in reached:
                        reached.add(dst)
                        queue.append(dst)
            self.assertEqual(reached, set(self.small))
            self.assertTrue(any((s[0]^s[2]) != (dst[0]^dst[2])
                                for s in self.small
                                for dst,_,_ in detector_events(s,a)))
            self.assertTrue(any((s[1]^s[3]) != (dst[1]^dst[3])
                                for s in self.small
                                for dst,_,_ in detector_events(s,a)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
