#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r43_two_sided_gauge import joint,relative,compare,run
class R43(unittest.TestCase):
 def test_common_gauge_motion(self):
  self.assertTrue(compare(joint(0,0),joint(s.Rational(1,2000),s.Rational(1,2000))))
 def test_relative_identity(self):
  p=s.Rational(1,2000);q=-p
  self.assertTrue(compare(joint(p,q),joint(0,relative(p,q))))
 def test_source_and_instrument_strict_descent(self):
  self.assertLess(joint(s.Rational(1,2000),-s.Rational(1,2000))['action'],
                  joint(0,0)['action'])
 def test_timelike_orientation(self):
  z=joint(s.Rational(1,2000),-s.Rational(1,2000))
  self.assertGreater(z['delta'],0);self.assertNotEqual(z['C'],0)
 def test_full(self):
  self.assertTrue(run()['same_outcome_if_source_is_held_fixed'])
if __name__=='__main__':unittest.main()
