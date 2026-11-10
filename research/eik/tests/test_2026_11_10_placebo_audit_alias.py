"""G2/G4: exact finite-population placebo/audit selection counterexample.

All eight source types are a *representation* (REP), not fundamental relata.
Run: python3 -m unittest -v test_2026_11_10_placebo_audit_alias.py
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import product
import unittest

ARMS = ('none', 'placebo', 'active')


def potential(world, arm, u, baseline=0):
    if arm == 'none':
        return baseline
    if u < 6:
        return u % 2
    if world == 'L':
        return 1 if arm == 'placebo' else 0
    if world == 'H':
        return 0 if arm == 'placebo' else 1
    raise ValueError(world)


def capture(arm, invited, u, full_audit=False):
    if arm == 'none':
        return 0, 0
    base = int(u < 4)
    audit = int(bool(invited) and u >= 4 and (full_audit or u < 6))
    return base, audit


def visible_law(world, baseline=0, full_audit=False):
    """Exact joint distribution of all recorded assignments, capture flags, values."""
    law = defaultdict(F)
    for arm, invited, u in product(ARMS, (0, 1), range(8)):
        base, audit = capture(arm, invited, u, full_audit)
        y = potential(world, arm, u, baseline)
        observed = y if (base or audit) else None
        law[(arm, invited, base, audit, observed)] += F(1, 3 * 2 * 8)
    return dict(law)


def mean(world, arm, baseline=0):
    return sum((F(potential(world, arm, u, baseline), 8) for u in range(8)), F(0))


def arm_bounds_from_invited(world, arm, full_audit=False):
    """Sharp Manski bounds under randomized invitation and no invitation backaction.

    For an arm, condition on invited=1 to recover the full population distribution
    of capture status and recorded outcomes. Unrecorded values can be either 0/1.
    """
    law = visible_law(world, full_audit=full_audit)
    observed_ones = sum((p * 6 for (a, z, b, c, y), p in law.items()
                         if a == arm and z == 1 and y == 1), F(0))
    missing = sum((p * 6 for (a, z, b, c, y), p in law.items()
                   if a == arm and z == 1 and y is None), F(0))
    return observed_ones, observed_ones + missing


def potential_with_audit_backaction(world, arm, invited, u, baseline=0):
    """Invited audit changes the otherwise hidden u>=4 outcome."""
    if arm == 'none':
        return baseline
    if u < 4 or invited:
        return u % 2
    if world == 'L':
        return 1 if arm == 'placebo' else 0
    if world == 'H':
        return 0 if arm == 'placebo' else 1
    raise ValueError(world)


def visible_with_audit_backaction(world, baseline=0):
    law = defaultdict(F)
    for arm, invited, u in product(ARMS, (0, 1), range(8)):
        base, audit = capture(arm, invited, u, full_audit=True)
        y = potential_with_audit_backaction(world, arm, invited, u, baseline)
        observed = y if (base or audit) else None
        law[(arm, invited, base, audit, observed)] += F(1, 48)
    return dict(law)


def mean_backaction(world, arm, invited):
    return sum((F(potential_with_audit_backaction(world, arm, invited, u), 8)
                for u in range(8)), F(0))


class PlaceboAuditAliasTests(unittest.TestCase):
    def test_joint_distribution_normalized(self):
        for world in ('L', 'H'):
            self.assertEqual(sum(visible_law(world).values()), F(1))

    def test_exact_visible_alias_with_three_randomized_arms(self):
        self.assertEqual(visible_law('L', baseline=0), visible_law('H', baseline=1))

    def test_every_recorded_field_is_compared(self):
        law = visible_law('L')
        self.assertTrue(any(a == 'active' and z == 1 and c == 1 and y == 1
                            for a, z, b, c, y in law))
        self.assertTrue(any(a == 'placebo' and z == 1 and b == 0 and c == 0 and y is None
                            for a, z, b, c, y in law))
        self.assertTrue(all(a != 'none' or (b == 0 and c == 0 and y is None)
                            for a, z, b, c, y in law))

    def test_opposite_causal_effects(self):
        self.assertEqual(mean('L', 'active') - mean('L', 'placebo'), F(-1, 4))
        self.assertEqual(mean('H', 'active') - mean('H', 'placebo'), F(1, 4))

    def test_sharp_partial_bounds(self):
        for arm in ('placebo', 'active'):
            self.assertEqual(arm_bounds_from_invited('L', arm), (F(3, 8), F(5, 8)))
            self.assertEqual(arm_bounds_from_invited('H', arm), (F(3, 8), F(5, 8)))
        lo_a, hi_a = arm_bounds_from_invited('L', 'active')
        lo_p, hi_p = arm_bounds_from_invited('L', 'placebo')
        self.assertEqual((lo_a - hi_p, hi_a - lo_p), (F(-1, 4), F(1, 4)))

    def test_both_extremes_attained(self):
        for world in ('L', 'H'):
            for arm in ('placebo', 'active'):
                lo, hi = arm_bounds_from_invited(world, arm)
                self.assertIn(mean(world, arm), (lo, hi))

    def test_randomization_does_not_rescue_unobserved_stratum(self):
        for world in ('L', 'H'):
            law = visible_law(world)
            for arm in ARMS:
                self.assertEqual(sum((p for (a, z, *_), p in law.items()
                                      if a == arm and z == 0), F(0)), F(1, 6))
                self.assertEqual(sum((p for (a, z, *_), p in law.items()
                                      if a == arm and z == 1), F(0)), F(1, 6))

    def test_perfect_invited_audit_identifies_active_placebo_effect(self):
        self.assertNotEqual(visible_law('L', full_audit=True),
                            visible_law('H', full_audit=True))
        for world in ('L', 'H'):
            for arm in ('placebo', 'active'):
                self.assertEqual(arm_bounds_from_invited(world, arm, True),
                                 (mean(world, arm), mean(world, arm)))

    def test_no_contact_baseline_still_unidentified_with_perfect_audit(self):
        self.assertEqual(visible_law('L', baseline=0, full_audit=True),
                         visible_law('L', baseline=1, full_audit=True))
        self.assertEqual(mean('L', 'placebo', 0) - mean('L', 'none', 0), F(5, 8))
        self.assertEqual(mean('L', 'placebo', 1) - mean('L', 'none', 1), F(-3, 8))

    def test_loss_is_identical_by_arm_and_invitation(self):
        for world in ('L', 'H'):
            law = visible_law(world)
            for arm in ('placebo', 'active'):
                for z in (0, 1):
                    miss = sum((p * 6 for (a, zz, b, c, y), p in law.items()
                                if a == arm and zz == z and y is None), F(0))
                    self.assertEqual(miss, F(1, 2) if z == 0 else F(1, 4))

    def test_negative_control_cut_audit_port(self):
        # Without audit invitation, observed reports are also aliased.
        for arm in ('placebo', 'active'):
            for world in ('L', 'H'):
                law = visible_law(world)
                self.assertEqual(sum((p * 6 for (a, z, b, c, y), p in law.items()
                                      if a == arm and z == 0 and y is None), F(0)), F(1, 2))

    def test_full_audit_backaction_worlds_remain_observationally_identical(self):
        self.assertEqual(visible_with_audit_backaction('L'),
                         visible_with_audit_backaction('H'))

    def test_full_audit_can_hide_opposite_no_audit_effects(self):
        self.assertEqual(mean_backaction('L', 'active', 0) -
                         mean_backaction('L', 'placebo', 0), F(-1, 2))
        self.assertEqual(mean_backaction('H', 'active', 0) -
                         mean_backaction('H', 'placebo', 0), F(1, 2))

    def test_full_audit_identifies_audited_regime_not_no_audit(self):
        for world in ('L', 'H'):
            self.assertEqual(mean_backaction(world, 'active', 1), F(1, 2))
            self.assertEqual(mean_backaction(world, 'placebo', 1), F(1, 2))

    def test_backaction_is_located_only_in_previously_missing_types(self):
        for world in ('L', 'H'):
            for arm in ('placebo', 'active'):
                for u in range(4):
                    self.assertEqual(potential_with_audit_backaction(world, arm, 0, u),
                                     potential_with_audit_backaction(world, arm, 1, u))

    def test_placebo_is_not_zero_effect_by_definition(self):
        self.assertEqual(mean('L', 'placebo', 0), F(5, 8))
        self.assertNotEqual(mean('L', 'placebo', 0), mean('L', 'none', 0))


if __name__ == '__main__':
    unittest.main()
