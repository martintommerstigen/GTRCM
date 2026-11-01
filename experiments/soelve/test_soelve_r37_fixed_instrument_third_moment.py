#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r37_fixed_instrument_third_moment import run,distribution,action,mstats,source_only,moment,triple_response,at,N,E
class R37(unittest.TestCase):
 def test_same_fixed_instruments(self):
  for a in (s.pi/3,s.pi/2):
   r=distribution(a)
   self.assertEqual(at(r,N),s.Rational(1,6))
   self.assertEqual(at(r,E),s.Rational(1,12))
   self.assertEqual(action(r),s.Rational(1,6))
 def test_identical_low_moments(self):
  A=distribution(s.pi/3);B=distribution(s.pi/2)
  self.assertEqual(mstats(A),mstats(B))
  for k in (1,2):
   self.assertEqual(moment(source_only(A),0,k),moment(source_only(B),0,k))
 def test_different_physical_third(self):
  self.assertEqual(triple_response(distribution(s.pi/3)),s.Rational(13,72))
  self.assertEqual(triple_response(distribution(s.pi/2)),s.Rational(7,36))
 def test_full(self):
  self.assertEqual(run()["entire_continuum"]["first_derivative"],"0")
if __name__=="__main__":unittest.main()
