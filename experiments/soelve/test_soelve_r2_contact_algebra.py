#!/usr/bin/env python3
import unittest
from fractions import Fraction as F
from soelve_r2_contact_algebra import (run,TRIANGLE,STAR,gate,skew,matmul,
                                        bracket,trace,closure,fixed_linear_dim,I)
class R2Tests(unittest.TestCase):
    def test_main(self):
        r=run("r2_operational_contact_results.json")
        self.assertEqual(r["triangle"]["third_order_forward_reverse_trace"],str(F(16,17)**3))
    def test_all_contact_reversible(self):
        for e in set(TRIANGLE+STAR):
            g=gate(*e)
            from soelve_r2_contact_algebra import transpose
            self.assertEqual(matmul(g,transpose(g)),I)
    def test_three_vs_six(self):
        self.assertEqual(closure([skew(*e) for e in TRIANGLE])[0],3)
        self.assertEqual(closure([skew(*e) for e in STAR])[0],6)
    def test_commutator_closes_hidden_leaf(self):
        a=skew(0,1);b=skew(0,2)
        # The commutator is a new leaf-to-leaf response direction.
        self.assertEqual(bracket(a,b),skew(1,2) if False else tuple(
            tuple(-skew(1,2)[i][j] for j in range(4)) for i in range(4)))
if __name__=="__main__":unittest.main()
