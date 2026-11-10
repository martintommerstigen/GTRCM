"""Vanja R19: observational saturation and falsification of capture independence.

Synthetic exact-rate models only. Poisson marking, event identity and calibrated
time are REPRESENTATION assumptions, not GTRCM-derived physical primitives.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def independent_completion(x, y, z):
    """Visible marks: U-only=x, D-only=y, both=z, all strictly positive."""
    assert x > 0 and y > 0 and z > 0
    lam = (x + z) * (y + z) / z
    pu = z / (y + z)
    pd = z / (x + z)
    hidden = x * y / z
    return lam, pu, pd, hidden


def visible_rates(lam, pu, pd, shared=F(1)):
    """Conditional independence after an optional unobserved common gate."""
    assert lam > 0 and all(F(0) < a <= 1 for a in (pu, pd, shared))
    return (
        lam * shared * pu * (1 - pd),
        lam * shared * (1 - pu) * pd,
        lam * shared * pu * pd,
    )


def correlated_completion(lam, x, y, z):
    """Any source rate at least the observed total gives a joint mark law."""
    assert lam >= x + y + z > 0
    return (F(1) - (x + y + z) / lam, x / lam, y / lam, z / lam)


def product_fraction(values):
    v = F(1)
    for x in values:
        v *= x
    return v


def independent_triple(lam, a, b, c, shared=F(1)):
    """Rates indexed by three detection bits, excluding invisible 000."""
    return {
        bits: lam * shared * product_fraction(
            eff if bit else 1 - eff for bit, eff in zip(bits, (a, b, c))
        )
        for bits in product((0, 1), repeat=3)
        if any(bits)
    }


class R19Tests(unittest.TestCase):
    def test_every_positive_two_channel_table_has_independent_fit(self):
        for x, y, z in product((F(1, 7), F(1), F(5, 3)), repeat=3):
            lam, pu, pd, hidden = independent_completion(x, y, z)
            self.assertEqual(visible_rates(lam, pu, pd), (x, y, z))
            self.assertEqual(lam, x + y + z + hidden)

    def test_source_rate_continuum_for_fixed_complete_visible_law(self):
        x, y, z = F(3, 5), F(2, 5), F(2, 5)
        base = x + y + z
        inferred = independent_completion(x, y, z)[0]
        self.assertEqual(inferred, F(2))
        for lam in (base, F(3, 2), inferred, F(4), F(17)):
            p00, p10, p01, p11 = correlated_completion(lam, x, y, z)
            self.assertEqual(sum((p00, p10, p01, p11)), F(1))
            self.assertEqual((lam * p10, lam * p01, lam * p11), (x, y, z))

    def test_independence_is_not_confirmed_by_exact_observed_fit(self):
        x, y, z = F(3, 5), F(2, 5), F(2, 5)
        lam, pu, pd, _ = independent_completion(x, y, z)
        self.assertEqual((lam, pu, pd), (F(2), F(1, 2), F(2, 5)))
        # The identical visible rates can come from a twice-as-fast source
        # with an unobserved common gate.
        self.assertEqual(visible_rates(F(4), pu, pd, F(1, 2)), (x, y, z))

    def test_three_channel_model_has_falsifiable_tetrad(self):
        r = independent_triple(F(5), F(2, 5), F(3, 5), F(4, 5))
        self.assertEqual(r[(1, 1, 1)] * r[(0, 0, 1)],
                         r[(1, 0, 1)] * r[(0, 1, 1)])
        changed = dict(r)
        changed[(1, 1, 1)] *= 2
        self.assertNotEqual(changed[(1, 1, 1)] * changed[(0, 0, 1)],
                            changed[(1, 0, 1)] * changed[(0, 1, 1)])

    def test_randomized_downstream_settings_cannot_remove_pre_gate(self):
        for pd in (F(1, 5), F(3, 5)):
            a = visible_rates(F(1), F(1, 2), pd)
            b = visible_rates(F(4), F(1, 2), pd, F(1, 4))
            self.assertEqual(a, b)
            self.assertEqual(independent_completion(*a)[0], F(1))
            self.assertEqual(a[0] + a[2], F(1, 2))

    def test_intervention_can_reject_fixed_source_independent_fit(self):
        first = visible_rates(F(2), F(1, 2), F(1, 5))
        second = visible_rates(F(3), F(1, 2), F(3, 5))
        self.assertNotEqual(independent_completion(*first)[0],
                            independent_completion(*second)[0])
        # A changed estimate rejects the *joint* package of fixed source
        # and conditional independence, not necessarily independence alone.

    def test_source_rate_lower_bound_is_observed_total(self):
        x, y, z = F(3, 5), F(2, 5), F(2, 5)
        total = x + y + z
        self.assertEqual(correlated_completion(total, x, y, z)[0], 0)
        with self.assertRaises(AssertionError):
            correlated_completion(total - F(1, 10), x, y, z)

    def test_three_channel_independent_fit_still_has_common_gate_alias(self):
        for a, b, c in [(F(1, 2), F(2, 3), F(3, 4)),
                        (F(1, 4), F(3, 5), F(4, 5))]:
            r = independent_triple(F(2), a, b, c)
            r_alias = independent_triple(F(4), a, b, c, shared=F(1, 2))
            self.assertEqual(r, r_alias)


if __name__ == "__main__":
    unittest.main(verbosity=2)
