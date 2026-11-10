"""Vanja R19b: independently constrained event-energy budget bounds hidden rate.

No physical power, energy or event was measured here. These are synthetic
conditional implications of assumed stationary source bookkeeping.
"""
from fractions import Fraction as F
import unittest


def independent_rate(x, y, z):
    assert min(x, y, z) > 0
    return (x + z) * (y + z) / z


def energy_interval(power, min_event_energy, max_event_energy):
    """Exact stationary no-storage, no-other-flux model: P=lambda*mean(E)."""
    assert power > 0 and 0 < min_event_energy <= max_event_energy
    return power / max_event_energy, power / min_event_energy


def correlated_completion(lam, x, y, z):
    assert lam >= x + y + z
    return ((lam - x - y - z) / lam, x / lam, y / lam, z / lam)


class EnergyBridgeTests(unittest.TestCase):
    def test_independence_falsified_by_independent_energy_upper_bound(self):
        x, y, z = F(3, 5), F(2, 5), F(2, 5)
        self.assertEqual(independent_rate(x, y, z), F(2))
        lo, hi = energy_interval(F(3), F(2), F(2))
        self.assertEqual((lo, hi), (F(3, 2), F(3, 2)))
        self.assertGreater(independent_rate(x, y, z), hi)
        self.assertEqual(sum(correlated_completion(F(3, 2), x, y, z)), F(1))

    def test_wider_energy_interval_only_partially_identifies_source(self):
        x, y, z = F(3, 5), F(2, 5), F(2, 5)
        lo, hi = energy_interval(F(3), F(3, 2), F(5, 2))
        # Observed total is 7/5; combine lower bound with energy interval.
        possible = (max(x + y + z, lo), hi)
        self.assertEqual(possible, (F(7, 5), F(2)))
        self.assertEqual(independent_rate(x, y, z), possible[1])
        self.assertLess(possible[0], possible[1])

    def test_conflicting_energy_and_visible_lower_bounds_reject_joint_model(self):
        x, y, z = F(3, 5), F(2, 5), F(2, 5)
        lo, hi = energy_interval(F(2), F(2), F(2))
        self.assertLess(hi, x + y + z)
        # This rejects the joint package of source-energy bookkeeping and
        # visible Poisson events, not the entire ontology.

    def test_unknown_storage_or_other_flux_removes_bound(self):
        x, y, z = F(3, 5), F(2, 5), F(2, 5)
        measured_input_power = F(3)
        min_energy = F(2)
        extra_stored_release = F(1)
        lam = independent_rate(x, y, z)
        self.assertEqual(lam * min_energy,
                         measured_input_power + extra_stored_release)
        # If an unmeasured reservoir supplies energy, input P alone cannot
        # exclude the independent source lambda=2.


if __name__ == '__main__':
    unittest.main(verbosity=2)
