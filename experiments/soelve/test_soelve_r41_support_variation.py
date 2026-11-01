#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r41_support_variation import rotate,state,tangent,run
class R41(unittest.TestCase):
 def test_derivative(self):
  self.assertEqual(tangent()[2],s.Rational(87615573227,740066079615))
 def test_strict_feasible_descent(self):
  a=state(0);b=state(-s.Rational(1,1000))
  self.assertLess(b["action"],a["action"])
  self.assertLess(b["boundedness"],2)
  self.assertGreater(b["discriminant"],0)
  self.assertNotEqual(b["C"],0)
 def test_same_local_operator_signature(self):
  y,p,R=rotate(-s.Rational(1,1000))
  self.assertEqual(y.rank(),2)
  self.assertEqual(s.trace(y),1)
  self.assertEqual(s.simplify(R.T*R-s.eye(3)),s.zeros(3))
 def test_full(self):
  self.assertIn("weight-only",run()["status"])
if __name__=="__main__":unittest.main()
