"""Vanja R25: exact selected-witness partial identification (REP/DER/NEG).
All tests are mathematical/model tests, not observations of a physical source.
"""
from fractions import Fraction as F
from itertools import product
import unittest

S = F(3, 4)  # natural-regime sensitivity, ASSUMED
FPR = F(1, 4)  # natural-regime false-positive rate, ASSUMED
A = F(3, 10)  # P(R=1,W=1), observed
B = F(1, 2)  # P(R=1,W=0), observed
M = 1 - A - B  # P(R=0), observed


def sharp_bounds(a=A, b=B, s=S, f=FPR):
    """Identified p=P(Src=1) from only selected W, assuming exact s>f."""
    if not (0 <= a <= 1 and 0 <= b <= 1 and a + b <= 1):
        raise ValueError("Invalid observed distribution")
    if not (0 <= f < s <= 1):
        raise ValueError("Uninformative/invalid witness calibration")
    m = 1 - a - b
    lo = max(F(0), (a - f) / (s - f))
    hi = min(F(1), (a + m - f) / (s - f))
    if lo > hi:
        raise ValueError("No calibrated latent completion")
    return lo, hi


def world(p, a=A, b=B, s=S, f=FPR):
    """Construct a full P(Src,W,R) with R depending on W but not Src|W."""
    p = F(p)
    w = f + (s - f) * p
    if not (a <= w <= 1 - b):
        raise ValueError("p incompatible with selected data")
    r1 = a / w if w else F(0)
    r0 = b / (1 - w) if w < 1 else F(0)
    joint = {}
    for src, witness in product((0, 1), repeat=2):
        source_weight = p if src else 1 - p
        witness_weight = (s if src else f) if witness else (1 - s if src else 1 - f)
        mass = source_weight * witness_weight
        keep = r1 if witness else r0
        joint[src, witness, 1] = mass * keep
        joint[src, witness, 0] = mass * (1 - keep)
    return joint


def observed(joint):
    return (
        sum(v for (src, w, r), v in joint.items() if r == 1 and w == 1),
        sum(v for (src, w, r), v in joint.items() if r == 1 and w == 0),
        sum(v for (src, w, r), v in joint.items() if r == 0),
    )


def check_calibration(joint, s=S, f=FPR):
    for src, target in ((1, s), (0, f)):
        denom = sum(v for (x, w, r), v in joint.items() if x == src)
        numer = sum(v for (x, w, r), v in joint.items() if x == src and w == 1)
        if denom:
            assert numer == denom * target


class SelectedWitnessTests(unittest.TestCase):
    def test_01_observed_mass(self):
        self.assertEqual((A, B, M), (F(3, 10), F(1, 2), F(1, 5)))

    def test_02_sharp_bounds(self):
        self.assertEqual(sharp_bounds(), (F(1, 10), F(1, 2)))

    def test_03_width_amplification(self):
        lo, hi = sharp_bounds()
        self.assertEqual(hi - lo, M / (S - FPR))
        self.assertEqual(hi - lo, F(2, 5))

    def test_04_lower_endpoint_full_law(self):
        j = world(F(1, 10))
        self.assertEqual(sum(j.values()), 1)
        self.assertEqual(observed(j), (A, B, M))
        check_calibration(j)
        self.assertEqual(sum(v for (x, w, r), v in j.items() if x), F(1, 10))

    def test_05_upper_endpoint_full_law(self):
        j = world(F(1, 2))
        self.assertEqual(sum(j.values()), 1)
        self.assertEqual(observed(j), (A, B, M))
        check_calibration(j)
        self.assertEqual(sum(v for (x, w, r), v in j.items() if x), F(1, 2))

    def test_06_every_intermediate_p_attainable(self):
        for k in range(10, 51):
            p = F(k, 100)
            j = world(p)
            self.assertEqual(observed(j), (A, B, M))
            check_calibration(j)

    def test_07_outside_interval_impossible(self):
        for p in (F(9, 100), F(51, 100)):
            with self.assertRaises(ValueError):
                world(p)

    def test_08_selection_changes_with_world(self):
        lower = world(F(1, 10))
        upper = world(F(1, 2))
        # Lower p: W=1 never missing; upper p: W=0 never missing.
        self.assertEqual(sum(v for (x, w, r), v in lower.items() if w == 1 and r == 0), 0)
        self.assertEqual(sum(v for (x, w, r), v in upper.items() if w == 0 and r == 0), 0)
        self.assertEqual(sum(v for (x, w, r), v in lower.items() if r == 0), M)
        self.assertEqual(sum(v for (x, w, r), v in upper.items() if r == 0), M)

    def test_09_convex_completions(self):
        lo = world(F(1, 10))
        hi = world(F(1, 2))
        for t in (F(0), F(1, 3), F(2, 3), F(1)):
            j = {key: (1-t)*lo[key] + t*hi[key] for key in lo}
            self.assertEqual(observed(j), (A, B, M))
            check_calibration(j)
            self.assertEqual(sum(v for (x, w, r), v in j.items() if x), (1-t)*F(1,10)+t*F(1,2))

    def test_10_independent_random_capture_positive_control(self):
        # Independent R with known P(R=1)=4/5 implies w=a/(4/5)=3/8.
        p = (A / (1-M) - FPR) / (S - FPR)
        self.assertEqual(p, F(1, 4))
        j = world(p)
        for witness in (0, 1):
            mass = sum(v for (src, w, r), v in j.items() if w == witness)
            kept = sum(v for (src, w, r), v in j.items() if w == witness and r == 1)
            self.assertEqual(kept / mass, 1-M)
        self.assertEqual(observed(j), (A, B, M))

    def test_11_same_entire_observed_sequence_law(self):
        j0, j1 = world(F(1, 10)), world(F(1, 2))
        q0, q1 = observed(j0), observed(j1)
        for n in range(1, 6):
            for seq in product(range(3), repeat=n):
                p0 = p1 = F(1)
                for i in seq:
                    p0 *= q0[i]
                    p1 *= q1[i]
                self.assertEqual(p0, p1)

    def test_12_no_missing_identifies_p(self):
        self.assertEqual(sharp_bounds(a=F(3, 8), b=F(5, 8)), (F(1,4), F(1,4)))

    def test_13_perfect_witness_width_equals_loss(self):
        self.assertEqual(sharp_bounds(s=F(1), f=F(0)), (A, A+M))

    def test_14_invalid_or_uninformative_rejected(self):
        with self.assertRaises(ValueError): sharp_bounds(a=F(3,4), b=F(1,2))
        with self.assertRaises(ValueError): sharp_bounds(s=F(1,2), f=F(1,2))
        with self.assertRaises(ValueError): sharp_bounds(a=F(0), b=F(1), s=F(3,4), f=F(1,4))

    def test_15_second_parameter_set(self):
        a, b, s, f = F(2,5), F(1,2), F(4,5), F(1,5)
        self.assertEqual(sharp_bounds(a,b,s,f), (F(1,3), F(1,2)))
        for p in (F(1,3), F(5,12), F(1,2)):
            j = world(p,a,b,s,f)
            self.assertEqual(observed(j), (a,b,1-a-b))
            check_calibration(j,s,f)

if __name__ == "__main__":
    unittest.main()
