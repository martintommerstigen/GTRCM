#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r28_gns_to_cfs_causal import run,rotated_pair,spec_cfs,full_gns_lift
from soelve_r27_gns_from_processes import gram
class R28(unittest.TestCase):
 def test_timelike(self):
  X,Y=rotated_pair(1,0)
  self.assertEqual(spec_cfs(X,Y,1)["class"],"timelike")
 def test_spacelike(self):
  X,Y=rotated_pair(s.Rational(3,5),s.Rational(4,5))
  self.assertEqual(spec_cfs(X,Y,1)["class"],"spacelike")
 def test_spectral_boundary_not_lightlike(self):
  X,Y=rotated_pair(2*s.sqrt(2)/3,s.Rational(1,3))
  z=spec_cfs(X,Y,1)
  self.assertEqual(z["class"],"spacelike")
  self.assertEqual(z["discriminant_2x2"],"0")
 def test_gns_embedding(self):
  X,Y=rotated_pair(1,0)
  self.assertEqual(full_gns_lift(X,1).rank(),2)
  self.assertEqual(gram(0),s.eye(6))
 def test_complete(self):
  r=run()
  self.assertEqual(r["lightlike_n2"]["class"],"lightlike")
  self.assertEqual(r["lightlike_n2"]["causal_lagrangian"],"19/4")
if __name__=="__main__": unittest.main()
