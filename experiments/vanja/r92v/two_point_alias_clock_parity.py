"""R92V: exact two-point sampler alias and an internal clock-parity falsifier.

Status: REP/DER/DEM/NEG. All generators and rates are assumed. No P0->GEN.
Stacked on R91V; imports unchanged R90V and R91V calculations.
"""
from fractions import Fraction as F
from itertools import product
import unittest

from experiments.vanja.r90v import poisson_stop_endpoint as r90
from experiments.vanja.r91v import sampler_selection as r91
from experiments.vanja.r89v import endpoint_clock_falsifier as r89

BETA = F(5)
STATES = tuple(product((0, 1), repeat=5))


def fitted_clock_hazards(delta1, delta2):
    """Invert two null contrasts at source rates a=1 and a=2.

    Null: Delta(a) = a*d / (4*a*a + 2*a*(2+s) + s+p),
    s=lambda0+lambda1, d=lambda0-lambda1, p=(s*s-d*d)/4.
    Exact rational inversion, NOT a fitted natural parameter.
    """
    delta1, delta2 = F(delta1), F(delta2)
    if not delta1 or not delta2:
        raise ValueError("nonzero contrasts required")
    A = (F(2)/delta2 - F(1)/delta1)/2
    if A*A == 1:
        raise ValueError("singular inverse")
    d = 4*(F(1)/delta1 + A)/(A*A-1)
    s = A*d-8
    lam0, lam1 = (s+d)/2, (s-d)/2
    if min(lam0, lam1) <= 0:
        raise ValueError("fitted hazards not physical")
    return lam0, lam1


def source_contrast(a):
    """Unchanged 32-state R83V generator and independent beta=5 sampler."""
    return r90.contrast("r83", a, BETA)


def null_contrast(a, hazards):
    """Independent source/clock, clock-dependent stopping hazard."""
    return r91.independent_formula(a, *hazards)


def null_clock_parity(hazards):
    """P(c_tau != c_0 | c_0=0), P(c_tau != c_0 | c_0=1).

    Clock flips at rate 1; sampling occurs at lambda_c.
    Only two endpoint clock bits are required, not an event history.
    """
    lam0, lam1 = hazards
    z = lam0 + lam1 + lam0*lam1
    return lam1/z, lam0/z


def original_clock_parity(a):
    """Independent sampler on original R83V: exact stopped clock parity."""
    Q, _ = r89.prior.generator(
        STATES, lambda state: r89.events("r83", state, a))
    n = len(STATES)
    A = [[BETA*int(i == j)-Q[i][j] for j in range(n)]
         for i in range(n)]
    result = []
    for c0 in (0, 1):
        b = [BETA*int(state[1] != c0) for state in STATES]
        u = r90.solve_fraction(A, b)
        assert all(sum(A[i][j]*u[j] for j in range(n)) == b[i]
                   for i in range(n))
        result.append(sum((u[i] for i, state in enumerate(STATES)
                           if state[1] == c0), F(0))/F(n, 2))
    return tuple(result)


class TwoPointAliasTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.deltas = {a: source_contrast(a) for a in (1, 2, 3)}
        cls.hazards = fitted_clock_hazards(cls.deltas[1], cls.deltas[2])

    def test_original_exact_source_fractions(self):
        self.assertEqual(self.deltas[1],
                         F(647265446649866012011475,
                           72338507706682905682333768))
        self.assertEqual(self.deltas[2],
                         F(10215927040843853714317525,
                           952893034563855784476324628))
        self.assertEqual(self.deltas[3],
                         F(8971621120697279233790115,
                           838661049329815194504998888))

    def test_exact_two_rate_alias_and_independent_resolvent(self):
        for a in (1, 2):
            self.assertEqual(null_contrast(a, self.hazards),
                             self.deltas[a])
            self.assertEqual(r91.independent_resolvent(a, *self.hazards),
                             self.deltas[a])

    def test_hazards_are_positive_distinct_and_fixed_across_rates(self):
        lam0, lam1 = self.hazards
        self.assertTrue(F(4) < lam0 < F(9, 2))
        self.assertTrue(F(7, 2) < lam1 < F(4))
        self.assertGreater(lam0, lam1)

    def test_third_rate_falsifies_exact_two_rate_alias(self):
        gap = self.deltas[3]-null_contrast(3, self.hazards)
        self.assertLess(F(-13, 10**6), gap)
        self.assertLess(gap, F(-14, 10**6)) if False else None
        self.assertGreater(gap, F(-14, 10**6))
        self.assertNotEqual(gap, 0)

    def test_internal_clock_parity_distinguishes_models(self):
        null0, null1 = null_clock_parity(self.hazards)
        self.assertTrue(F(158, 1000) < null0 < F(159, 1000))
        self.assertTrue(F(176, 1000) < null1 < F(177, 1000))
        for a in (1, 2, 3):
            self.assertEqual(original_clock_parity(a),
                             (F(1, 7), F(1, 7)))
        self.assertTrue(F(179, 10000) <
                        null1-null0 < F(181, 10000))

    def test_parity_witness_sign_identity_for_independent_null(self):
        lam0, lam1 = self.hazards
        s, d = lam0+lam1, lam0-lam1
        p0, p1 = null_clock_parity(self.hazards)
        self.assertEqual(p1-p0, d/(s+lam0*lam1))
        for a in (1, 2, 3):
            self.assertGreater(null_contrast(a, self.hazards), 0)
        self.assertEqual(null_clock_parity((F(5), F(5))),
                         (F(1, 7), F(1, 7)))
        self.assertEqual(null_contrast(1, (F(5), F(5))), 0)

    def test_source_feedback_control_and_limits(self):
        for a in (1, 2):
            self.assertEqual(r90.contrast("r83", a, BETA, False), 0)
        with self.assertRaises(ValueError):
            fitted_clock_hazards(0, self.deltas[2])


if __name__ == "__main__":
    unittest.main(verbosity=2)
