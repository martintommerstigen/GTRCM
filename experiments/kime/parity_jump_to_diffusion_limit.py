#!/usr/bin/env python3
"""Kime R41: R37's n-way hidden law difference vanishes in a regular
small-step Markov diffusion limit, even though at every finite h the
full global laws remain different and all proper projections are identical.

For each nonempty coordinate subset S, two opposite jump increments
+/- h 1_S occur each at rate (1 ± delta*(-1)^|S|)/(2 h²), delta=1/2.

For n>=3, same projected generator for EVERY proper subset for all h,
same exact local drift b_i=0, and same entire covariance matrix:
 A_ii=2^(n-1), A_ij=2^(n-2) (i!=j).

Difference of full generators on smooth test f:
 (L+ - L-) f = delta/h² * [product_i(I-T_{+h,i}) f
                          +product_i(I-T_{-h,i}) f]
 = O(h^(n-2)) for even n, O(h^(n-1)) for odd n,
provided enough derivatives uniformly bounded.
The common second-order diffusion generator is 1/2 A_ij ∂i∂j f.

This scaling SUPPRESSES higher-order interaction information, not
fundamental ontological exclusion of n-way processes.
"""
from fractions import Fraction as F
from itertools import product

def subs(n):
    return range(1,1<<n)

def rate(n,S,law,delta,h):
    weight=-1 if S.bit_count()%2 else 1
    return (F(1)+law*delta*weight)/(2*h*h)

def covariance(n,law,delta,h):
    a=[[F(0) for _ in range(n)] for _ in range(n)]
    for S in subs(n):
        r=rate(n,S,law,delta,h)
        for i in range(n):
            if not S&(1<<i):continue
            for j in range(n):
                if S&(1<<j):
                    a[i][j]+=2*r*h*h
    return a

def fingerprint(n,law,delta,h):
    # f = x1^2 * product of x2..xn for n odd; for n even,
    # f = product x1..xn, evaluated only at x=0.
    # A non-full subset has f(h 1_S)=0, so only full mask contributes.
    degree=n+(n%2)
    S=(1<<n)-1
    fplus=h**degree
    fminus=(-h)**degree
    assert fminus==fplus
    return rate(n,S,law,delta,h)*(fplus+fminus)

def main():
    checks=0
    delta=F(1,2)
    for n in (3,4,5,6):
        for h in (F(1,2),F(1,4),F(1,8),F(1,16)):
            a=covariance(n,1,delta,h)
            b=covariance(n,-1,delta,h)
            assert a==b
            for i in range(n):
                for j in range(n):
                    target=2**(n-1) if i==j else 2**(n-2)
                    assert a[i][j]==target
                    checks+=1
            difference=fingerprint(n,1,delta,h)-fingerprint(n,-1,delta,h)
            degree=n+(n%2)
            expected=2*delta*(-1 if n%2 else 1)*h**(degree-2)
            assert difference==expected,(n,h,difference,expected)
            print('n=%d h=%s full-law difference on degree-%d probe=%s'
                  %(n,h,degree,difference))
        # Scaling by h -> h/2 reduces hidden difference by 2^(degree-2).
        test=F(1,4)
        one=fingerprint(n,1,delta,test)-fingerprint(n,-1,delta,test)
        two=fingerprint(n,1,delta,test/2)-fingerprint(n,-1,delta,test/2)
        assert one/two==2**(n+(n%2)-2)
    print('PASS',checks,'exact pair covariance equality checks')
    print('All proper projected jump rate laws are equal via complement parity cancellation.')
    print('Each finite h has real n-way difference, but regular diffusion limit erases it.')
    print('NEG: path continuity alone does not imply this, R39 remains counterexample.')
    print('LIMIT: bounded delta, +/- symmetric jumps, 1/h² scaling, generator domain and'
          ' smooth tests are additional hypotheses, not GTRCM P0-P11 consequences.')
if __name__=='__main__': main()
