#!/usr/bin/env python3
"""Exact bounded physical messenger first-passage (conditional REP).
Provenance: Vilde copy-birth; Truls critical q-clique; Inger Lise qth-power path.
Run: python3 fuel_exact.py. Standard library only.
"""
from functools import lru_cache
from fractions import Fraction
from math import factorial

def hit(q,d,R,lam,mu,rho):
    lam,mu,rho=(Fraction(x) for x in (lam,mu,rho))
    Z=lam+mu+rho
    @lru_cache(None)
    def f(x,r):
        if x<=0:return Fraction(1)
        if r==0 or x>q*r:return Fraction(0)
        return sum((lam/Z)**b*(mu/Z)*f(x+b-q,r-1)
                   for b in range(q*r-x+1))
    return f(d,R)

def main():
    for q in range(2,9):
        for label,lam in [('uniform',1),('port',factorial(q))]:
            d=4*q;R=4;mu=rho=1
            exact=hit(q,d,R,lam,mu,rho)
            formula=Fraction(mu,lam+mu+rho)**R
            assert exact==formula
            assert hit(q,2*q,R,lam,mu,rho)>=exact
            print('PASS q',q,label,'d=4q,R=4',exact,float(exact),
                  'd=2q,R=4',float(hit(q,2*q,R,lam,mu,rho)))
    for q in range(2,7):
        for d in range(1,q+1):
            r=Fraction(7,12)
            assert hit(q,d,1,7,3,2)==Fraction(1,4)*(1-r**(q-d+1))/(1-r)
    print('PASS: all exact rational and geometric-series controls')
if __name__=='__main__':main()
