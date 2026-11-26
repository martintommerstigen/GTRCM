"""Prisme's independent C2 countercheck, 2026-11-26.

Original University C2 stays unchanged. This checks only the finite-state,
shared-Q(t=0), reversible hidden-bit toy model, not physical measurement.
"""
import unittest
from fractions import Fraction as F
from itertools import product

S=((0,0),(0,1),(1,0),(1,1))
P1=dict(zip(S,(F(7,20),F(3,20),F(3,20),F(7,20))))

def p0(delta):
    d=F(delta)
    if not F(0)<=d<=F(1,10):raise ValueError('delta outside fixture range')
    return dict(zip(S,(F(2,5)+d,F(1,10),F(1,10),F(2,5)-d)))

def full_history(p):
    out={(x,y):F(0) for x,y in product(S,repeat=2)}
    for x,b in product(S,(0,1)):
        y=(x[0]^b,x[1]^b)
        out[x,y]+=p[x]*F(1,2)
    return out

def final(hist):
    return {y:sum((hist[x,y] for x in S),F(0)) for y in S}

def tv(a,b):
    return sum((abs(a[k]-b[k]) for k in a),F(0))/2

class PrismeC2Countercheck(unittest.TestCase):
    def test_unchanged_bath_and_orbit_masses(self):
        for k in range(11):
            d=F(k,100)
            self.assertEqual(sum(p0(d).values()),1)
            self.assertEqual(p0(d)[(0,0)]+p0(d)[(1,1)],F(4,5))
            self.assertEqual(p0(d)[(0,1)]+p0(d)[(1,0)],F(1,5))

    def test_full_and_final_tv_piecewise_exact(self):
        # Same U, same Q(b|x)=1/2; only P0's distribution within one
        # complement orbit changes. Exact TVfull = .1+max(0,delta-.05).
        for k in range(11):
            d=F(k,100)
            a,b=full_history(p0(d)),full_history(P1)
            self.assertEqual(tv(a,b),F(1,10)+max(F(0),d-F(1,20)))
            self.assertEqual(tv(final(a),final(b)),F(1,10))
            self.assertLessEqual(tv(final(a),final(b)),tv(a,b))

    def test_small_imbalance_tv_equal_but_not_sufficient(self):
        d=F(1,100)
        a,b=full_history(p0(d)),full_history(P1)
        fa,fb=final(a),final(b)
        self.assertEqual(tv(a,b),tv(fa,fb))
        self.assertEqual(tv(a,b),F(1,10))
        # Same X2=(0,0), different conditional X1. This violates
        # statistical sufficiency even though the TV test is green.
        y=(0,0);x=(0,0)
        self.assertEqual(a[x,y]/fa[y],F(41,80))
        self.assertEqual(b[x,y]/fb[y],F(1,2))
        self.assertNotEqual(a[x,y]/fa[y],b[x,y]/fb[y])

    def test_large_imbalance_tv_gap_as_university_control(self):
        a,b=full_history(p0(F(1,10))),full_history(P1)
        self.assertEqual(tv(a,b),F(3,20))
        self.assertEqual(tv(final(a),final(b)),F(1,10))
        self.assertEqual(a[(0,0),(0,0)]/final(a)[(0,0)],F(5,8))

    def test_reversible_shared_permutation(self):
        for x,b in product(S,(0,1)):
            y=(x[0]^b,x[1]^b)
            z=(y[0]^b,y[1]^b)
            self.assertEqual(z,x)
            self.assertEqual(y[0]^y[1],x[0]^x[1])

    def test_parameter_guard(self):
        for d in (F(-1,100),F(11,100)):
            with self.assertRaises(ValueError):p0(d)

if __name__=='__main__':
    unittest.main(verbosity=2)
