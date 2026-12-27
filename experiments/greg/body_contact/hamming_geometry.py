"""Exact idealized Hamming neighborhoods. No GPU or Greg imports.
Uniform random address model, fixed radius; actual query uses empirical radius/ties.
"""
from math import comb
from fractions import Fraction
import unittest
import json

def ball(n,r):
    return sum(comb(n,k) for k in range(max(0,min(n,r)+1)))
def intersection(n,r,m):
    return sum(comb(m,j)*ball(n-m,r-max(j,m-j)) for j in range(m+1))
def overlap(n,r,m):
    return Fraction(intersection(n,r,m),ball(n,r))
def expected_radius(n,units,minimum):
    return next(r for r in range(n+1) if ball(n,r)*units >= minimum*2**n)
class TestGeometry(unittest.TestCase):
    def test_small_spaces_exhaustive(self):
        for n in range(1,9):
            for r in range(n+1):
                for m in range(n+1):
                    b=(1<<m)-1
                    actual=sum(x.bit_count()<=r and (x^b).bit_count()<=r for x in range(1<<n))
                    self.assertEqual(actual,intersection(n,r,m))
    def test_expected_radius(self):
        n=256;u=2**20;k=1024;r=expected_radius(n,u,k)
        self.assertLess(Fraction(ball(n,r-1)*u,2**n),k)
        self.assertGreaterEqual(Fraction(ball(n,r)*u,2**n),k)
    def test_identical_address(self):
        self.assertEqual(overlap(256,104,0),1)
    def test_one_bit_not_one_over_256(self):
        r=expected_radius(256,2**20,1024)
        self.assertGreater(1-overlap(256,r,1),Fraction(1,256))
        self.assertGreater(1-overlap(256,r,13),Fraction(13,256))
if __name__=="__main__":
    s=unittest.defaultTestLoader.loadTestsFromTestCase(TestGeometry)
    result=unittest.TextTestRunner(verbosity=2).run(s)
    if not result.wasSuccessful():raise SystemExit(1)
    n=256;u=2**20;r=expected_radius(n,u,1024)
    print(json.dumps(dict(radius=r,expected_size=float(Fraction(ball(n,r)*u,2**n)),
        overlap={m:float(overlap(n,r,m)) for m in [0,1,2,4,8,13,32]},
        expected_previous_radius_size=float(Fraction(ball(n,r-1)*u,2**n)))))
