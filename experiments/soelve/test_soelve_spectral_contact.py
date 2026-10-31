#!/usr/bin/env python3
import unittest
from soelve_spectral_contact import adjacency,check,returns,neighborhood,clique_count,study,mul

class Tests(unittest.TestCase):
    def setUp(self):
        self.R=adjacency('rook');self.S=adjacency('shrikhande')
    def test_strongly_regular(self):
        self.assertTrue(check(self.R));self.assertTrue(check(self.S))
    def test_return_sequences(self):
        self.assertEqual(returns(self.R,12),returns(self.S,12))
    def test_nonisomorphic_witness(self):
        self.assertEqual(clique_count(self.R,4),8)
        self.assertEqual(clique_count(self.S,4),0)
    def test_neighbor_structure(self):
        self.assertEqual(neighborhood(self.R),([3,3],2))
        self.assertEqual(neighborhood(self.S),([6],0))
    def test_quadratic_identity(self):
        for g in (self.R,self.S):
            gg=mul(g,g)
            self.assertTrue(all(gg[i][j]==4*int(i==j)+2 for i in range(16) for j in range(16)))
    def test_full_study(self):
        self.assertEqual(study(8)['common']['laplacian_spectrum'],{'0':1,'4':6,'8':9})
if __name__=='__main__':unittest.main()
