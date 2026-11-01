#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r45_all_two_atom_trace_one_global import run
class R45(unittest.TestCase):
 def test_global_lower_bound(self):
  lam=s.symbols('lam',real=True)
  self.assertEqual(s.simplify((lam*lam+(1-lam)**2)/2-s.Rational(1,4)-(lam-s.Rational(1,2))**2),0)
 def test_attainment_and_boundedness(self):
  r=run()
  self.assertEqual(r['global_minimum_two_atom_action'],'1/4')
  self.assertEqual(r['attaining_boundedness_T'],'1/2')
 def test_forces_rank_one_achronal(self):
  r=run()
  self.assertTrue(r['all_minimizers_official_CFS_temporal_C_zero'])
 def test_distinguishes_older_restricted_minima(self):
  a=run()['comparison']
  self.assertGreater(s.sympify(a['R44_fixed_spectra_all_orientations']),
                    s.sympify(a['R45_all_two_atom_local_trace_one']))
 def test_reproducible(self):
  self.assertIn('two-atom',run()['status'])
if __name__=='__main__':unittest.main()
