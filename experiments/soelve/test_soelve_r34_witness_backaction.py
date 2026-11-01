#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r34_witness_backaction import evaluate,run
class R34Tests(unittest.TestCase):
 def test_both_chiralities_backreact(self):
  for sign in (1,-1):
   r=evaluate(sign)
   self.assertEqual(r["unconditioned_source_fidelity"],"9/16")
   self.assertEqual(r["unconditioned_source_HS_change_squared"],"7/16")
 def test_conditional_backaction(self):
  a=evaluate(1);b=evaluate(-1)
  self.assertEqual(a["conditional_source_fidelity_after_Y_plus"],"13/20")
  self.assertEqual(b["conditional_source_fidelity_after_Y_plus"],"5/12")
 def test_global_reversibility(self):
  self.assertTrue(evaluate(1)["full_unitary_inverse_restores_initial_joint_amplitude"])
 def test_all(self):
  self.assertTrue(run()["coherent_full_inverse_without_readout"])
if __name__=="__main__":unittest.main()
