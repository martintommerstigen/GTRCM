"""G2/G4 exact sensitivity analysis for audited versus unaudited outcomes.

The sensitivity epsilon is an EXTERNAL assumption, not inferred from audit data.
"""
from fractions import Fraction as F
from itertools import product
import unittest


def audit_mean():
    return F(1, 2)  # u=0..7, audited report u mod 2


def unaudited_mean(hidden):
    # u=0..3 are already captured, hence fixed; u=4..7 are hidden without audit
    assert len(hidden) == 4
    return F(2 + sum(hidden), 8)


def effect_interval(mu_a, mu_p, eps_a, eps_p):
    """Sharp binary-mean bound given |mu_arm^1-mu_arm^0| <= eps_arm."""
    la, ua = max(F(0), mu_a - eps_a), min(F(1), mu_a + eps_a)
    lp, up = max(F(0), mu_p - eps_p), min(F(1), mu_p + eps_p)
    return la - up, ua - lp


class AuditSensitivityTests(unittest.TestCase):
    def test_all_256_hidden_potential_outcome_pairs(self):
        values = set()
        for a in product((0, 1), repeat=4):
            for p in product((0, 1), repeat=4):
                values.add(unaudited_mean(a) - unaudited_mean(p))
        self.assertEqual(values, {F(i, 8) for i in range(-4, 5)})

    def test_unchanged_visible_audit_mean_for_all_256_worlds(self):
        for a in product((0, 1), repeat=4):
            for p in product((0, 1), repeat=4):
                self.assertEqual(audit_mean(), F(1, 2))
                self.assertEqual(audit_mean(), F(1, 2))

    def test_exact_sharp_bound_at_quarter_sensitivity(self):
        self.assertEqual(effect_interval(F(1, 2), F(1, 2), F(1, 4), F(1, 4)),
                         (F(-1, 2), F(1, 2)))

    def test_extremes_attained(self):
        self.assertEqual(unaudited_mean((0, 0, 0, 0)) -
                         unaudited_mean((1, 1, 1, 1)), F(-1, 2))
        self.assertEqual(unaudited_mean((1, 1, 1, 1)) -
                         unaudited_mean((0, 0, 0, 0)), F(1, 2))

    def test_zero_backaction_assumption_identifies_audited_contrast(self):
        self.assertEqual(effect_interval(F(1, 2), F(1, 2), F(0), F(0)),
                         (F(0), F(0)))

    def test_one_sided_sensitivity_still_allows_both_signs(self):
        # Both arms' audit responses weakly exceed their no-audit responses.
        # Each unaudited arm may be 1/4 or 1/2; contrast can be either sign.
        candidates = [a for a in product((0, 1), repeat=4)
                      if all(y <= (u % 2) for u, y in zip(range(4, 8), a))]
        values = {unaudited_mean(a) - unaudited_mean(p)
                  for a in candidates for p in candidates}
        self.assertIn(F(-1, 4), values)
        self.assertIn(F(1, 4), values)

    def test_asymmetric_sensitivity(self):
        self.assertEqual(effect_interval(F(1, 2), F(1, 2), F(1, 8), F(1, 4)),
                         (F(-3, 8), F(3, 8)))

    def test_boundary_clipping(self):
        self.assertEqual(effect_interval(F(1), F(0), F(1, 4), F(1, 4)),
                         (F(1, 2), F(1)))


if __name__ == '__main__':
    unittest.main()
