#!/usr/bin/env python3
"""Kime R38 independent matrix-exponential audit of R37.

For n=3 and n=4, construct *whole-state* generators on 2^n configurations
directly, not reusing R37's Fraction marginal sums. Test every initial
configuration, every proper projected subset, every possible projected
outcome, at multiple times: two distinct full laws have exactly matching
marginal statistics. Yet full matrices differ.
"""
import numpy as np
from scipy.linalg import expm

def generator(n,sign):
    count=1<<n
    Q=np.zeros((count,count))
    for x in range(count):
        for S in range(1,count):
            rate=1+sign*.5*(-1 if S.bit_count()%2 else 1)
            Q[x,x^S]+=rate
        Q[x,x]=-Q[x].sum()
    return Q

def main():
    checks=0
    for n in (3,4):
        qp=generator(n,+1)
        qm=generator(n,-1)
        assert np.allclose(qp,qp.T)
        assert np.allclose(qm,qm.T)
        assert np.max(np.abs(qp-qm))>=1.
        for t in (.05,.2,.7):
            Ep=expm(qp*t);Em=expm(qm*t)
            assert np.max(abs(Ep-Em))>1e-6
            for x in range(1<<n):
                for T in range(1,(1<<n)-1):
                    for obs in range(1<<n):
                        if obs&T!=obs:continue
                        plus=sum(Ep[x,y] for y in range(1<<n) if y&T==obs)
                        minus=sum(Em[x,y] for y in range(1<<n) if y&T==obs)
                        assert abs(plus-minus)<1e-11,(n,t,x,T,obs,plus,minus)
                        checks+=1
        print('n=',n,'Q matrices inequivalent, projected t-families identical to 1e-11 PASS')
    print('TOTAL independent full CTMC matrix comparisons',checks,'PASS')
    print('R37 parity / n-way coupling difference physically testable only through joint enough access.')
if __name__=='__main__':main()
