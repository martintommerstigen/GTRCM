"""Vanja R20: exact conditional-identifiability and intervention-backaction tests.

All numbers are rational. These are synthetic regime representations,
not observations of nature or a GTRCM microevent generator.
"""
from dataclasses import dataclass
from fractions import Fraction as F
from unittest import TestCase, main

X, Y, Z = F(3, 5), F(2, 5), F(2, 5)
VISIBLE = (X, Y, Z)
VISIBLE_TOTAL = sum(VISIBLE)
E_PER_EVENT = F(2)


@dataclass(frozen=True)
class World:
    name: str
    baseline_rate: F
    baseline_store_release: F
    audited_rate: F
    audited_store_release: F

    def state(self, audited: bool):
        if audited:
            return self.audited_rate, self.audited_store_release
        return self.baseline_rate, self.baseline_store_release


A = World("A", F(3, 2), F(0), F(3, 2), F(0))
B = World("B", F(2), F(1), F(3, 2), F(0))


def source_mark_rates(world: World, audited: bool):
    rate, _ = world.state(audited)
    assert rate >= VISIBLE_TOTAL
    # All three observed marks are fixed. The hidden 00 category differs.
    return (*VISIBLE, rate - VISIBLE_TOTAL)


def source_mark_probabilities(world: World, audited: bool):
    rate, _ = world.state(audited)
    return tuple(v / rate for v in source_mark_rates(world, audited))


def meter_readouts(world: World, audited: bool):
    rate, store_release = world.state(audited)
    net = E_PER_EVENT * rate - store_release
    if audited:
        # A source-local witness, full rank *in the audited regime only*.
        return (net, E_PER_EVENT * rate)
    # Two independently built instruments measure the same net flow,
    # the second in a known doubled calibration. Rank remains one.
    return (net, 2 * net)


def observed_signature(world: World, audited: bool):
    rates = source_mark_rates(world, audited)
    return {
        "visible_poisson_mark_rates": rates[:3],
        "mean_ledger_readouts": meter_readouts(world, audited),
        "witness_rate": world.audited_rate if audited else None,
    }


def det2(matrix):
    (a, b), (c, d) = matrix
    return a * d - b * c


def infer_rate_and_store(matrix, observed):
    determinant = det2(matrix)
    if determinant == 0:
        raise ValueError("rank-deficient: source rate not identifiable")
    (a, b), (c, d) = matrix
    y1, y2 = observed
    return ((d*y1 - b*y2) / determinant,
            (-c*y1 + a*y2) / determinant)


def bounded_rate_interval(mean_power, energy_per_event, capacity, duration):
    """Expected-rate bound from an explicitly closed energy budget.

    E[Delta storage] = (P - e*lambda)*T; assuming initial/final
    storage expectations both in [0,capacity] implies |E[Delta]|<=capacity.
    This is NOT a pathwise finite-storage Poisson theorem.
    """
    if energy_per_event <= 0 or duration <= 0 or capacity < 0:
        raise ValueError("requires e>0, T>0, capacity>=0")
    return ((mean_power - capacity/duration)/energy_per_event,
            (mean_power + capacity/duration)/energy_per_event)


class VanjaR20Tests(TestCase):
    def test_visible_total_and_hidden_marks(self):
        self.assertEqual(VISIBLE_TOTAL, F(7, 5))
        self.assertEqual(source_mark_rates(A, False)[3], F(1, 10))
        self.assertEqual(source_mark_rates(B, False)[3], F(3, 5))

    def test_valid_probabilities_all_arms(self):
        for world in (A, B):
            for audited in (False, True):
                p = source_mark_probabilities(world, audited)
                self.assertEqual(sum(p), 1)
                self.assertTrue(all(F(0) <= v <= F(1) for v in p))

    def test_baseline_observation_equivalence(self):
        self.assertEqual(observed_signature(A, False), observed_signature(B, False))
        self.assertEqual(meter_readouts(A, False), (F(3), F(6)))

    def test_audited_observation_equivalence(self):
        self.assertEqual(observed_signature(A, True), observed_signature(B, True))
        self.assertEqual(meter_readouts(A, True), (F(3), F(3)))

    def test_randomized_audit_cannot_split_joint_observables(self):
        # Equal conditional laws for each randomized arm imply equal joint laws
        # for any identical randomization distribution independent of world.
        for audited in (False, True):
            self.assertEqual(observed_signature(A, audited),
                             observed_signature(B, audited))

    def test_baseline_ledger_matrix_is_rank_one(self):
        matrix = ((F(2), F(-1)), (F(4), F(-2)))
        self.assertEqual(det2(matrix), 0)
        with self.assertRaises(ValueError):
            infer_rate_and_store(matrix, (F(3), F(6)))

    def test_hidden_deformation_is_kernel(self):
        d_rate, d_store = B.baseline_rate - A.baseline_rate, B.baseline_store_release - A.baseline_store_release
        self.assertEqual((d_rate, d_store), (F(1, 2), F(1)))
        self.assertEqual(2*d_rate - d_store, 0)
        self.assertEqual(4*d_rate - 2*d_store, 0)

    def test_audit_full_rank_identifies_only_audited_regime(self):
        matrix = ((F(2), F(-1)), (F(2), F(0)))
        self.assertEqual(det2(matrix), F(2))
        for world in (A, B):
            self.assertEqual(infer_rate_and_store(matrix, meter_readouts(world, True)), (F(3, 2), F(0)))

    def test_worlds_have_distinct_unobserved_audit_effects(self):
        self.assertEqual(A.audited_rate - A.baseline_rate, 0)
        self.assertEqual(B.audited_rate - B.baseline_rate, F(-1, 2))
        self.assertEqual(observed_signature(A, False), observed_signature(B, False))
        self.assertEqual(observed_signature(A, True), observed_signature(B, True))

    def test_noninvasive_baseline_witness_splits_models(self):
        # A third *actually independent* measurement with known coupling
        # and no audit-induced change would give 2*lambda at baseline.
        self.assertEqual(E_PER_EVENT*A.baseline_rate, F(3))
        self.assertEqual(E_PER_EVENT*B.baseline_rate, F(4))

    def test_finite_closed_storage_partially_identifies_mean_rate(self):
        lo, hi = bounded_rate_interval(F(3), F(2), F(10), F(20))
        self.assertEqual((lo, hi), (F(5, 4), F(7, 4)))
        self.assertTrue(lo <= A.baseline_rate <= hi)
        self.assertFalse(lo <= B.baseline_rate <= hi)

    def test_short_window_cannot_exclude_high_rate(self):
        lo, hi = bounded_rate_interval(F(3), F(2), F(10), F(10))
        self.assertEqual((lo, hi), (F(1), F(2)))
        self.assertTrue(lo <= B.baseline_rate <= hi)

    def test_unmetered_external_supply_restores_high_rate(self):
        # An omitted +1 energy/time flow makes lambda=2, store release=0
        # compatible with a recorded input of P=3: 3+1=2*2.
        self.assertEqual(F(3) + F(1), E_PER_EVENT*B.baseline_rate)

    def test_no_universal_bound_without_positive_event_energy(self):
        with self.assertRaises(ValueError):
            bounded_rate_interval(F(3), F(0), F(10), F(20))


if __name__ == '__main__':
    main()
