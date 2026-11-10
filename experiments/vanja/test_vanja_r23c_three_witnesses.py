#!/usr/bin/env python3
"""Vanja R23c: three binary witnesses; conditional independence is a physical premise."""
from fractions import Fraction as F
from itertools import product
from math import isqrt
import unittest

Z,O=F(0),F(1)
PA,PB=F(1,19),F(9,19)
F0,S0=F(3,10),F(3,5)


def product_bernoulli(pars):
    return {bits:prod([p if bit else O-p for p,bit in zip(pars,bits)])
            for bits in product((0,1),repeat=len(pars))}


def prod(xs):
    a=O
    for x in xs:a*=x
    return a


def mix(p,a,b):
    return {k:(O-p)*a[k]+p*b[k] for k in a}


def expectation(d,indices):
    return sum((v*prod([F(bits[i]) for i in indices]) for bits,v in d.items()),Z)


def moment2(d,i,j):
    return expectation(d,(i,j))-expectation(d,(i,))*expectation(d,(j,))


def moment3(d):
    m=[expectation(d,(i,)) for i in range(3)]
    return sum((v*prod([F(bits[i])-m[i] for i in range(3)]) for bits,v in d.items()),Z)


def sqrt_fraction(x):
    a,b=isqrt(x.numerator),isqrt(x.denominator)
    assert a*a==x.numerator and b*b==x.denominator
    return F(a,b)


def reconstruct_p(d):
    c12,c13,c23=(moment2(d,0,1),moment2(d,0,2),moment2(d,1,2))
    assert c12*c13*c23>0
    t=moment3(d)
    ratio=t*t/(c12*c13*c23)
    root=sqrt_fraction(ratio/(ratio+4))
    # Positive contrasts (s_i-f_i>0) make sign(t)=sign(1-2p).
    return (O-root)/2 if t>0 else (O+root)/2


class R23cTests(unittest.TestCase):
    def setUp(self):
        self.low=product_bernoulli((F0,)*3)
        self.high=product_bernoulli((S0,)*3)
        self.A=mix(PA,self.low,self.high)

    def test_normalization(self):
        for d in (self.low,self.high,self.A):self.assertEqual(sum(d.values()),O)
    def test_three_witnesses_identify_occupancy_given_conditional_independence(self):
        self.assertEqual(reconstruct_p(self.A),PA)
        self.assertEqual(reconstruct_p(mix(PB,self.low,self.high)),PB)
    def test_nonzero_pair_covariance_and_third_moment(self):
        self.assertGreater(moment2(self.A,0,1),Z)
        self.assertGreater(moment3(self.A),Z)
    def test_correlated_hidden_mode_alias(self):
        # Q0=(189/190)P0+(1/190)P1, Q1=(17/19)P0+(2/19)P1.
        # In B, conditional witnesses are correlated; each still responds to b.
        q0=mix(F(1,190),self.low,self.high)
        q1=mix(F(2,19),self.low,self.high)
        self.assertEqual(mix(PB,q0,q1),self.A)
        for i in range(3):
            self.assertEqual(expectation(q1,(i,))-expectation(q0,(i,)),F(3,100))
    def test_conditional_independence_fails_in_alias_B(self):
        q0=mix(F(1,190),self.low,self.high)
        self.assertNotEqual(moment2(q0,0,1),Z)
        self.assertEqual(moment2(self.low,0,1),Z)
    def test_same_observations_wrong_inference_if_independence_assumed(self):
        q0=mix(F(1,190),self.low,self.high)
        q1=mix(F(2,19),self.low,self.high)
        observed_B=mix(PB,q0,q1)
        self.assertEqual(reconstruct_p(observed_B),PA)
        self.assertNotEqual(reconstruct_p(observed_B),PB)
    def test_positive_contrast_not_sufficient(self):
        q0=mix(F(1,190),self.low,self.high)
        q1=mix(F(2,19),self.low,self.high)
        for i in range(3):self.assertGreater(expectation(q1,(i,)),expectation(q0,(i,)))


if __name__=='__main__': unittest.main(verbosity=2)
