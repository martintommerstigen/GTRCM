"""R61: exact relative-covariance alias and fourth-participant falsifier.

Conditional mathematics in a chosen centered finite-variance model, NOT a
GTRCM-generated physical law. Standard library only.
"""
import itertools
import math
import unittest
from fractions import Fraction as F

A = (1, 1, -2)
B = (1, 2, -3)
C = (2, 1, -3)


def quadratic(sigma, g):
    assert len(sigma) == len(g) and all(len(r) == len(g) for r in sigma)
    return sum(g[i] * sigma[i][j] * g[j]
               for i in range(len(g)) for j in range(len(g)))


def diag_alias_three(sigma):
    """Unique diagonal D with g' Sigma g = g' D g for every sum(g)=0."""
    assert len(sigma) == 3 and all(len(r) == 3 for r in sigma)
    c12, c13, c23 = sigma[0][1], sigma[0][2], sigma[1][2]
    assert sigma[1][0] == c12 and sigma[2][0] == c13 and sigma[2][1] == c23
    return (sigma[0][0]-c12-c13+c23,
            sigma[1][1]-c12-c23+c13,
            sigma[2][2]-c13-c23+c12)


def pair_width(sigma, i, j, k2=0):
    g = [0] * len(sigma)
    g[i], g[j] = 1, -1
    return quadratic(sigma, g) + k2


def triple_width(sigma, g, k3=0):
    assert sum(g) == 0
    return quadratic(sigma, g) + k3


def r60_recover(sigma, k2, k3):
    s12 = pair_width(sigma, 0, 1, k2)
    s13 = pair_width(sigma, 0, 2, k2)
    s23 = pair_width(sigma, 1, 2, k2)
    ta = triple_width(sigma, A, k3)
    tb = triple_width(sigma, B, k3)
    d1, d2 = s12-s23, s12-s13
    v3 = (tb-ta-3*d2)/8
    v1, v2 = v3+d1, v3+d2
    return (v1, v2, v3, s12-v1-v2, ta-v1-v2-4*v3)


def four_point_contrasts(sigma, k2=0):
    s = lambda i, j: pair_width(sigma, i, j, k2)
    return (s(0,1)+s(2,3)-s(0,2)-s(1,3),
            s(0,1)+s(2,3)-s(0,3)-s(1,2))


def invisible_shift(diagonal, a):
    """Sigma = diag(diagonal) + 1 a' + a 1': invisible for sum(g)=0."""
    n = len(diagonal)
    return tuple(tuple((diagonal[i] if i == j else 0) + a[i]+a[j]
                       for j in range(n)) for i in range(n))


class RelativeCovarianceTests(unittest.TestCase):
    def setUp(self):
        self.sigma = ((F(1),F(1,5),F(0)),
                      (F(1,5),F(2),F(0)),
                      (F(0),F(0),F(3)))
        self.d = (F(4,5),F(9,5),F(16,5))
        self.diag = tuple(tuple(self.d[i] if i == j else F(0)
                                for j in range(3)) for i in range(3))

    def test_three_body_alias_is_exact_for_all_integer_relative_geometries(self):
        self.assertEqual(diag_alias_three(self.sigma), self.d)
        for x, y in itertools.product(range(-8,9), repeat=2):
            g = (x,y,-x-y)
            self.assertEqual(quadratic(self.sigma,g), quadratic(self.diag,g))

    def test_original_covariance_is_positive_definite(self):
        self.assertGreater(self.sigma[0][0], 0)
        self.assertGreater(self.sigma[0][0]*self.sigma[1][1]-self.sigma[0][1]**2,0)
        self.assertGreater((self.sigma[0][0]*self.sigma[1][1]-self.sigma[0][1]**2)*self.sigma[2][2],0)
        self.assertTrue(all(x>0 for x in self.d))

    def test_r60_five_measurements_cannot_detect_correlation(self):
        k2,k3=F(5),F(11)
        self.assertEqual(r60_recover(self.sigma,k2,k3), (*self.d,k2,k3))
        self.assertNotEqual(self.d, tuple(self.sigma[i][i] for i in range(3)))
        for i,j in ((0,1),(0,2),(1,2)):
            self.assertEqual(pair_width(self.sigma,i,j,k2),pair_width(self.diag,i,j,k2))
        for g in (A,B,C):
            self.assertEqual(triple_width(self.sigma,g,k3),triple_width(self.diag,g,k3))

    def test_heldout_identity_passes_correlated_counterexample(self):
        s13=pair_width(self.sigma,0,2,F(5))
        s23=pair_width(self.sigma,1,2,F(5))
        tc=triple_width(self.sigma,C,F(11))
        tb=triple_width(self.sigma,B,F(11))
        self.assertEqual(tc-tb-3*(s13-s23), 0)
        self.assertEqual(tc-tb, -3)

    def test_heldout_identity_is_matrix_identity_without_independence(self):
        e13=(1,0,-1);e23=(0,1,-1)
        for i,j in itertools.product(range(3),repeat=2):
            self.assertEqual(C[i]*C[j]-B[i]*B[j],
                             3*(e13[i]*e13[j]-e23[i]*e23[j]))

    def test_gaussian_full_relative_distributions_identical(self):
        for g in ((1,-1,0),A,B,C,(5,-7,2)):
            for p in (0.1,0.5,2.0):
                x=math.exp(-0.5*p*p*float(quadratic(self.sigma,g)))
                y=math.exp(-0.5*p*p*float(quadratic(self.diag,g)))
                self.assertEqual(x,y)

    def test_fourth_participant_four_point_contrasts_reject_generic_correlation(self):
        sig4=((F(1),F(1,5),F(0),F(0)),
              (F(1,5),F(2),F(0),F(0)),
              (F(0),F(0),F(3),F(0)),
              (F(0),F(0),F(0),F(4)))
        self.assertEqual(four_point_contrasts(sig4,F(5)), (F(-2,5),F(-2,5)))

    def test_fourth_participant_independent_control(self):
        sig4=tuple(tuple(F(i+1) if i==j else F(0) for j in range(4)) for i in range(4))
        self.assertEqual(four_point_contrasts(sig4,F(5)), (0,0))

    def test_fourth_participant_does_not_detect_every_correlation(self):
        v=(F(1),F(2),F(3),F(4))
        a=(F(1,100),F(1,100),F(1,100),F(1,100))
        sig=invisible_shift(v,a)
        self.assertNotEqual(sig[0][1],0)
        self.assertEqual(four_point_contrasts(sig,F(5)), (0,0))
        for x,y,z in itertools.product(range(-2,3),repeat=3):
            g=(x,y,z,-x-y-z)
            self.assertEqual(quadratic(sig,g),sum(v[i]*g[i]**2 for i in range(4)))

    def test_geometry_specific_kernel_drift_is_detectable_but_not_covariance(self):
        s13=pair_width(self.sigma,0,2,F(5))
        s23=pair_width(self.sigma,1,2,F(5))
        residual=triple_width(self.sigma,C,F(23,2))-triple_width(self.sigma,B,F(11))-3*(s13-s23)
        self.assertEqual(residual,F(1,2))

    def test_no_absolute_translation_reference_assumed(self):
        for g in (A,B,C):
            self.assertEqual(sum(g),0)
            for x in ((F(1),F(2),F(3)),(F(-4),F(7),F(2))):
                self.assertEqual(sum(gi*(xi+F(9)) for gi,xi in zip(g,x)),sum(gi*xi for gi,xi in zip(g,x)))


if __name__ == '__main__':
    unittest.main(verbosity=2)
