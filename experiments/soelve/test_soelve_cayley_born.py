import unittest
from fractions import Fraction as F
from soelve_cayley_born import (audit,cayley,orthogonal,norm2,apply,I)

class CayleyBornTests(unittest.TestCase):
    def test_exhaustive(self):
        a=audit()['law_selection']
        self.assertEqual(a['tested_matrices'],625)
        self.assertEqual(a['orthogonal_exactly'],5)
    def test_exact(self):
        C=cayley(((F(0),-F(1,2)),(F(1,2),F(0))))
        self.assertTrue(orthogonal(C))
        for x in [(-4,3),(0,1),(7,-11)]:
            xx=tuple(F(v) for v in x)
            self.assertEqual(norm2(xx),norm2(apply(C,xx)))
    def test_not_every_reciprocity_conserves(self):
        C=cayley(((F(0),F(1,2)),(F(1,2),F(0))))
        self.assertFalse(orthogonal(C))
    def test_probability(self):
        b=audit()['probability_bridge']
        t=b['tests']
        self.assertAlmostEqual(t[2]['orthogonal_additivity_residual'],0.,places=12)
if __name__=='__main__':unittest.main()
