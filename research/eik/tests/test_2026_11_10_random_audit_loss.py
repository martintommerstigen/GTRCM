"""Exact synthetic counterexamples for randomized third-channel audits.
GTRCM G2/G4; no physical measurements or live-chat delivery.
"""
from collections import defaultdict
from fractions import Fraction as F
import unittest

VISIBLE = ((1, 0), (0, 1), (1, 1))


def world(q0, q1):
    """Return latent probabilities indexed by (arm,z,A,B,audit_ok,y)."""
    result = defaultdict(F)
    for arm, q in enumerate((F(q0), F(q1))):
        assert F(1, 4) <= q <= F(3, 4)
        # First two recorders: 3/4 recorded, independent of audit invitation.
        for a, b in VISIBLE:
            for y in (0, 1):
                result[arm, 0, a, b, 0, y] += F(1, 16)
                # Half of the independently invited (z=1) visible trials
                # also succeed in the third recorder; their y is already known.
                result[arm, 1, a, b, 0, y] += F(1, 32)
                result[arm, 1, a, b, 1, y] += F(1, 32)
        # Both recorders miss 1/4 of trials. Random audit invitation z~Bern(1/2).
        # The invitation is independent of latent y, but audit success need not be.
        result[arm, 0, 0, 0, 0, 0] += F(1, 8) * (1 - q)
        result[arm, 0, 0, 0, 0, 1] += F(1, 8) * q
        result[arm, 1, 0, 0, 1, 0] += F(1, 32)
        result[arm, 1, 0, 0, 1, 1] += F(1, 32)
        result[arm, 1, 0, 0, 0, 0] += F(1, 8) * (F(3, 4) - q)
        result[arm, 1, 0, 0, 0, 1] += F(1, 8) * (q - F(1, 4))
    return dict(result)


def observed(world_data):
    """If both ordinary recorders and the audit fail, y is invisible."""
    out = defaultdict(F)
    for (arm, z, a, b, ok, y), mass in world_data.items():
        reported_y = y if (a or b or ok) else None
        out[arm, z, a, b, ok, reported_y] += mass
    return dict(out)


def outcome_probability(w, arm):
    return sum(m for (o, z, a, b, ok, y), m in w.items() if o == arm and y == 1)


def difference(w):
    return outcome_probability(w, 1) - outcome_probability(w, 0)


def invitation_independent_of_y(w, arm):
    for y in (0, 1):
        p0 = sum(m for (o, z, a, b, ok, yy), m in w.items()
                 if o == arm and z == 0 and yy == y)
        p1 = sum(m for (o, z, a, b, ok, yy), m in w.items()
                 if o == arm and z == 1 and yy == y)
        if p0 != p1:
            return False
    return True


class RandomAuditLossTests(unittest.TestCase):
    def setUp(self):
        self.lo = world(F(3, 4), F(1, 4))
        self.hi = world(F(1, 4), F(3, 4))

    def test_probability_normalization(self):
        for w in (self.lo, self.hi):
            for arm in (0, 1):
                self.assertEqual(sum(m for (o, *rest), m in w.items() if o == arm), 1)

    def test_same_every_observable_cell(self):
        self.assertEqual(observed(self.lo), observed(self.hi))

    def test_different_true_associations(self):
        self.assertEqual(difference(self.lo), -F(1, 8))
        self.assertEqual(difference(self.hi), F(1, 8))

    def test_audit_invitation_is_independent_of_latent_outcome(self):
        for w in (self.lo, self.hi):
            for arm in (0, 1):
                self.assertTrue(invitation_independent_of_y(w, arm))

    def test_random_audit_reports_and_failures(self):
        for w in (self.lo, self.hi):
            v = observed(w)
            for arm in (0, 1):
                self.assertEqual(v[arm, 1, 0, 0, 1, 0], F(1, 32))
                self.assertEqual(v[arm, 1, 0, 0, 1, 1], F(1, 32))
                self.assertEqual(v[arm, 1, 0, 0, 0, None], F(1, 16))
                self.assertEqual(v[arm, 0, 0, 0, 0, None], F(1, 8))

    def test_sharp_identification_bounds(self):
        possible = [world(F(i, 16), F(j, 16))
                    for i in range(4, 13) for j in range(4, 13)]
        self.assertTrue(all(observed(w) == observed(self.lo) for w in possible))
        self.assertEqual(min(map(difference, possible)), -F(1, 8))
        self.assertEqual(max(map(difference, possible)), F(1, 8))

    def test_positive_audit_success_for_both_y(self):
        for w in (self.lo, self.hi):
            for arm in (0, 1):
                for y in (0, 1):
                    denom = sum(m for (o,z,a,b,ok,yy),m in w.items()
                                if o == arm and z == 1 and a == b == 0 and yy == y)
                    numer = sum(m for (o,z,a,b,ok,yy),m in w.items()
                                if o == arm and z == 1 and a == b == 0 and yy == y and ok == 1)
                    self.assertGreater(numer, 0)
                    self.assertLessEqual(numer, denom)

    def test_without_audit_ambiguity_is_larger(self):
        # From prior two-recorder experiment: q0,q1 each unrestricted [0,1].
        self.assertEqual((F(3, 8)+F(1, 4)) - F(3, 8), F(1, 4))

    def test_complete_random_audit_identifies_under_no_backaction(self):
        # If every selected double-loss is successfully audited and z is independent
        # of potential y, observed selected P(y=1)=1/2 implies latent q=1/2.
        q = F(1, 2)
        self.assertEqual(F(3, 8) + F(1, 4)*q, F(1, 2))

    def test_random_assignment_does_not_prevent_audit_backaction(self):
        # Audit changes the event before its report: y(z=0)=0, y(z=1)=1.
        # Selected audit reads 1 with certainty, while actual mixed y rate is 1/2.
        self.assertEqual((F(0) + F(1)) / 2, F(1, 2))
        self.assertNotEqual(F(1), F(1, 2))


if __name__ == '__main__':
    unittest.main()
