"""GTRCM R84V: equilibrium snapshot alias, stationary two-time law access.

SOURCE: R83V's *unchanged* 32-state generator (imported directly).
REP: finite reversible CTMC, physical coordinates already assumed by R83V.
DER: stationary single-time snapshots are law-blind for a=1 and a=2.
DER: stationary r/r and w/w lag correlations first distinguish a at
     derivative orders five and seven respectively.
DER (conditional): an isothermal, equal-energy realization requires at
     least k_B*T*D(mu||pi) preparation work, with extra physical assumptions.
NEG: this does not generate rates, temperature, an autonomous two-time
     reader, or a fundamental clock from P0.
Run: python3 -m unittest -v experiments.vanja.r84v.equilibrium_lag_resource
"""
from fractions import Fraction as F
from math import exp, log
import unittest
from experiments.vanja.r83v import reciprocal_witness_feedback as r83

S = r83.S
INDEX = r83.INDEX
PI = [F(1, 32)] * 32


def q_on_observable(a, f):
    return [sum((rate * (f[INDEX[dest]] - f[i])
                 for dest, rate in r83.transitions(s, a)), F(0))
            for i, s in enumerate(S)]


def lag_derivatives(a, coordinate, nmax=8):
    """d^n/dt^n E_pi[X(0)X(t)] at t=0; X is r or w."""
    x = [F(s[coordinate]) for s in S]
    u = x[:]
    out = []
    for _ in range(nmax + 1):
        out.append(sum((x[i] * u[i] for i in range(32)), F(0)) / 32)
        u = q_on_observable(a, u)
    return out


def stationary_conditioned(coordinate):
    """Law-independent pi conditioned on an initial observed bit=1."""
    return [F(1, 16) if s[coordinate] else F(0) for s in S]


def lag_interval(a, coordinate):
    """Rigorous rational interval for E_pi[X(0)X(1)]."""
    initial = stationary_conditioned(coordinate)
    poly, tail = r83.poisson_polynomial(initial, r83.rows(a))
    lo_exp, hi_exp = r83.exp_minus_interval()
    value = sum((poly[i] for i, s in enumerate(S)
                 if s[coordinate]), F(0))
    # The conditioning event has probability exactly one half.
    return lo_exp * value / 2, (hi_exp * value + tail) / 2


def float_distribution(a, initial, t=1., terms=120):
    """Numerical cross-check; certificates above use rational bounds."""
    p = [float(v) for v in initial]
    rows = r83.rows(a)
    out = [0.] * 32
    weight = exp(-6 * t)
    for n in range(terms + 1):
        for i in range(32):
            out[i] += weight * p[i]
        next_p = [0.] * 32
        for i, pi in enumerate(p):
            if pi:
                for j, pij in rows[i].items():
                    next_p[j] += pi * float(pij)
        p = next_p
        weight *= 6 * t / (n + 1)
    return out


def mixed_preparation(q):
    p0, p1 = r83.prepare(0), r83.prepare(1)
    return [(1-q)*float(p0[i]) + q*float(p1[i])
            for i in range(32)]


def relative_entropy_uniform(p):
    return sum(x * log(32*x) for x in p if x > 0)


def prep_free_energy_nats(q):
    """Conditional isothermal equal-energy free energy, in k_B*T units."""
    h = -q*log(q) - (1-q)*log(1-q)
    return 3*log(2) - h


class EquilibriumLagTests(unittest.TestCase):
    def test_same_uniform_equilibrium_and_full_state_snapshot_alias(self):
        for a in (1, 2):
            self.assertEqual(r83.step(PI, r83.rows(a)), PI)
        # All 32 terminal microstate probabilities agree, not only r,w.
        self.assertEqual(sum(PI[i] for i, s in enumerate(S)
                             if s[3] and s[4]), F(1, 4))

    def test_irreducibility_not_assumed_from_detailed_balance(self):
        for a in (1, 2):
            seen, frontier = {S[0]}, [S[0]]
            while frontier:
                for dest, _ in r83.transitions(frontier.pop(), a):
                    if dest not in seen:
                        seen.add(dest)
                        frontier.append(dest)
            self.assertEqual(len(seen), 32)

    def test_reader_fifth_derivative_gate(self):
        one, two = lag_derivatives(1, 3), lag_derivatives(2, 3)
        self.assertEqual(one[:5], two[:5])
        self.assertEqual(two[5] - one[5], F(-17, 32))

    def test_witness_seventh_derivative_gate(self):
        one, two = lag_derivatives(1, 4), lag_derivatives(2, 4)
        self.assertEqual(one[:7], two[:7])
        self.assertEqual(two[7] - one[7], F(-1, 4))

    def test_exact_finite_lag_law_contrast(self):
        for coordinate in (3, 4):
            c1, c2 = lag_interval(1, coordinate), lag_interval(2, coordinate)
            self.assertLess(c2[1], c1[0])
            self.assertLess(c1[1] - c1[0], F(1, 10**20))
            self.assertLess(c2[1] - c2[0], F(1, 10**20))

    def test_preparation_resource_and_relaxation(self):
        q = .625768923145404  # R83V's printed q*, not a new calibration.
        mu = mixed_preparation(q)
        self.assertAlmostEqual(sum(mu), 1., places=14)
        d0 = relative_entropy_uniform(mu)
        self.assertAlmostEqual(d0, prep_free_energy_nats(q), places=12)
        self.assertAlmostEqual(d0, 1.418272350830724, places=12)
        for a in (1, 2):
            d1 = relative_entropy_uniform(float_distribution(a, mu, 1.))
            d3 = relative_entropy_uniform(float_distribution(a, mu, 3.))
            self.assertGreater(d0, d1)
            self.assertGreater(d1, d3)


if __name__ == "__main__":
    for coordinate, name in ((3, "reader"), (4, "witness")):
        one, two = lag_derivatives(1, coordinate), lag_derivatives(2, coordinate)
        first = next(n for n in range(len(one)) if one[n] != two[n])
        c1, c2 = lag_interval(1, coordinate), lag_interval(2, coordinate)
        print(name, "first derivative", first, "delta", two[first]-one[first])
        print(name, "C_a1(1)", float(sum(c1)/2),
              "C_a2(1)", float(sum(c2)/2))
    print("conditional preparation free energy / kBT:",
          prep_free_energy_nats(.625768923145404))
    unittest.main()
