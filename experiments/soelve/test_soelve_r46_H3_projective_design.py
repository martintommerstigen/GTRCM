#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r46_H3_projective_design import run,bases
class R46(unittest.TestCase):
 def test_mub_count(self):
  self.assertEqual(sum(len(v) for v in bases()),12)
 def test_global_sector_bound(self):
  self.assertEqual(run()['d3_lower_bound'],'1/12')
 def test_boundedness(self):
  self.assertEqual(run()['boundedness_T'],'1/6')
 def test_temporal_no_go(self):
  self.assertTrue(run()['all_temporal_C_zero'])
if __name__=='__main__':unittest.main()
