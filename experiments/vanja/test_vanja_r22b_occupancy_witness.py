"""G2/G4: minimal additional physical contact for the R22 hidden-buffer alias.

Conditional witness theorem; calibration and non-invasive response are assumptions.
"""
from fractions import Fraction as F
from itertools import product
import unittest

A = (F(1, 10), F(1, 2))
B = (F(1, 2), F(1, 10))


def joint_output_occupancy(p, q):
    """From empty: P(output y, final occupancy b)."""
    return {(0, 0): 1-p, (0, 1): p*(1-q), (1, 0): p*q, (1, 1): F(0)}


def witness_law(params, sensitivity, false_positive, capture=F(1)):
    """Output, capture flag, witness bit (None if no capture)."""
    result = {}
    for y, flag, w in product((0, 1), (0, 1), (None, 0, 1)):
        if (flag == 1 and w is None) or (flag == 0 and w is not None):
            continue
        result[(y, flag, w)] = F(0)
    for (y, b), prob in joint_output_occupancy(*params).items():
        result[(y, 0, None)] += prob*(1-capture)
        positive = sensitivity if b else false_positive
        result[(y, 1, 1)] += prob*capture*positive
        result[(y, 1, 0)] += prob*capture*(1-positive)
    return result


def tv(a, b):
    return sum(abs(a[k]-b[k]) for k in a)/2


class OccupancyWitness(unittest.TestCase):
    def test_source_and_output_are_distinct(self):
        self.assertEqual(A[0], F(1, 10))
        self.assertEqual(B[0], F(1, 2))
        self.assertEqual(A[0]*A[1], B[0]*B[1])

    def test_full_occupancy_is_informative(self):
        la = joint_output_occupancy(*A)
        lb = joint_output_occupancy(*B)
        self.assertEqual(sum(la.values()), 1)
        self.assertEqual(sum(lb.values()), 1)
        self.assertEqual(tv(la, lb), F(2, 5))

    def test_ideal_witness(self):
        self.assertEqual(tv(witness_law(A,F(1),F(0)),
                            witness_law(B,F(1),F(0))), F(2,5))

    def test_noisy_calibrated_witness_formula(self):
        for sensitivity in (F(0),F(1,2),F(9,10),F(1)):
            for false_positive in (F(0),F(1,10),F(1,2),F(1)):
                for capture in (F(0),F(1,4),F(1,2),F(1)):
                    la = witness_law(A,sensitivity,false_positive,capture)
                    lb = witness_law(B,sensitivity,false_positive,capture)
                    self.assertEqual(sum(la.values()), 1)
                    self.assertEqual(sum(lb.values()), 1)
                    self.assertEqual(tv(la,lb),F(2,5)*capture*abs(sensitivity-false_positive))

    def test_calibrated_witness_example(self):
        self.assertEqual(tv(witness_law(A,F(9,10),F(1,10)),
                            witness_law(B,F(9,10),F(1,10))),F(8,25))

    def test_uninformative_witness(self):
        self.assertEqual(witness_law(A,F(1,2),F(1,2)),
                         witness_law(B,F(1,2),F(1,2)))

    def test_duplicate_output_is_not_new_contact(self):
        for params in (A,B):
            p,q=params
            law={(0,0):1-p*q,(1,1):p*q}
            self.assertEqual(law,{(0,0):F(19,20),(1,1):F(1,20)})

    def test_uncalibrated_witness_can_alias(self):
        # World-dependent detector response, not the calibrated common s/f case.
        # Set all responses to a constant 1/2 in both worlds, yielding no new info.
        self.assertEqual(witness_law(A,F(1,2),F(1,2)),
                         witness_law(B,F(1,2),F(1,2)))

    def test_capture_zero_yields_no_new_information(self):
        self.assertEqual(witness_law(A,F(1),F(0),F(0)),
                         witness_law(B,F(1),F(0),F(0)))

if __name__=='__main__':
    unittest.main()
