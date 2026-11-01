#!/usr/bin/env python3
import unittest
from fractions import Fraction as F
from soelve_r3_loop_witness import gate,mul,trans,identity,response_trace,run
class LoopTests(unittest.TestCase):
    def test_every_case(self):
        r=run("r3_causal_contact_loops.json")
        self.assertEqual(r["tested"],21)
    def test_orientation_sign(self):
        # Reversing one contact orientation reverses the cyclic trace.
        e=((0,1),(1,2),(0,2))
        f=((1,0),(1,2),(0,2))
        a,_=response_trace(3,e,F(1,2))
        b,_=response_trace(3,f,F(1,2))
        self.assertEqual(a,-b)
    def test_reversibility(self):
        U,s=gate(4,(1,3),F(1,3))
        self.assertEqual(mul(U,trans(U)),identity(4))
if __name__=="__main__": unittest.main()
