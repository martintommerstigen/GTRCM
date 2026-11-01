#!/usr/bin/env python3
import unittest
import sympy as s
from soelve_r32_physical_chirality_witness import (
  case,run,evolve,witness_probability,rho_0,rho_plus,rho_y_plus,
  rho_y_minus,X,Y,CONTROLLED_CYCLE,C01,C12,ancilla_plus)
class R32Tests(unittest.TestCase):
 def test_reversible_full_four_qubit_circuit(self):
  self.assertEqual(CONTROLLED_CYCLE,C12*C01)
  self.assertEqual(CONTROLLED_CYCLE.H*CONTROLLED_CYCLE,s.eye(16))
 def test_no_pairwise_difference(self):
  self.assertEqual(case(1)["all_three_pairwise_comparisons"],
                   case(-1)["all_three_pairwise_comparisons"])
 def test_actual_ancilla_projections(self):
  a=evolve(rho_0,rho_plus,rho_y_plus)[1]
  b=evolve(rho_0,rho_plus,rho_y_minus)[1]
  self.assertEqual(witness_probability(a,Y),s.Rational(5,8))
  self.assertEqual(witness_probability(b,Y),s.Rational(3,8))
  self.assertEqual(witness_probability(a,X),witness_probability(b,X))
 def test_relative_conjugate_apparatus(self):
  a=evolve(rho_0,rho_plus,rho_y_plus)[1]
  b=evolve(rho_0,rho_plus,rho_y_minus)[1]
  self.assertEqual(b,a.conjugate())
  self.assertEqual(witness_probability(a,Y),witness_probability(b,-Y))
 def test_incoherent_reference(self):
  blank=s.Matrix([[1,0],[0,0]])
  state=evolve(rho_0,rho_plus,rho_y_plus,ancilla=blank)[1]
  self.assertEqual(witness_probability(state,Y),s.Rational(1,2))
 def test_complete(self):
  self.assertTrue(run()["different_witness_reactions"])
if __name__=="__main__":unittest.main()
