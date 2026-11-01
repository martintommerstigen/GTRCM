#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r29_discriminant_cone import run,theoretical,X,Y,example,a,bx,by,bz
class R29(unittest.TestCase):
 def test_signature(self):
  _,_,sign=theoretical()
  self.assertEqual(sign,dict(positive=1,negative=2,zero=1))
 def test_two_categories(self):
  self.assertEqual(example({a:0,bz:0,bx:1,by:0})["causal_spectral_class"],"spacelike")
  self.assertEqual(example({a:s.Rational(1,2),bz:s.Rational(3,2),bx:0,by:0})["causal_spectral_class"],"timelike")
 def test_null_boundary(self):
  x=example({a:0,bz:2*s.sqrt(2),bx:1,by:0})
  self.assertEqual(x["discriminant"],"0")
  self.assertEqual(x["causal_spectral_class"],"spacelike")
 def test_algebra(self):
  D=s.factor(s.trace(X*Y)**2-4*(X*Y).det())
  self.assertEqual(s.simplify(D-((3*a+bz)**2-8*(bx**2+by**2))),0)
 def test_all(self):
  self.assertTrue(run()["simultaneous_unitary_relabeling_invariant"])
if __name__=="__main__":unittest.main()
