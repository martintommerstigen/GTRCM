#!/usr/bin/env python3
"""Optional scipy/numpy exact-operator numerics for internal relative-clock
first-passage on Truls/Vilde/Inger Lise q-path frontier model.
No physical light cone, no GR, no ontological time or law generation.
Install numpy scipy; run python3 first_passage.py.
"""
import numpy as np
from scipy.sparse import diags
from scipy.sparse.linalg import spsolve
from math import factorial

def first_passage(q,lam,mu,rho,dmax=1600):
    if q<1 or lam<=0 or mu<=0 or rho<0:raise ValueError()
    a=np.full(dmax,lam+mu+rho,float)
    upper=np.full(dmax-1,-lam,float)
    lower=np.full(dmax-q,-mu,float)
    source=np.zeros(dmax)
    for d in range(1,min(q,dmax)+1):source[d-1]=mu
    M=diags([lower,a,upper],[-q,0,1],shape=(dmax,dmax),format="csc")
    result=spsolve(M,source)
    return result

def cramer_root(q,lam,mu):
    if lam<=q*mu:return 1.
    lo=1e-30;hi=1.-1e-11
    f=lambda r:lam*r**(q+1)-(lam+mu)*r**q+mu
    assert f(lo)>0 and f(hi)<0
    for _ in range(100):
        m=(lo+hi)/2
        if f(m)>0:lo=m
        else:hi=m
    return (lo+hi)/2

def main():
    for q in range(2,8):
        for name,lam,mu in [
            ("uniform",1,1),("ports",factorial(q),1),
            ("ports_and_meter",factorial(q),factorial(q))]:
            d=4*q
            a=first_passage(q,lam,mu,1,dmax=400)[d-1]
            b=first_passage(q,lam,mu,1,dmax=1800)[d-1]
            assert abs(a-b)<1e-10
            root=cramer_root(q,lam,mu)
            if lam>q*mu:
                ever=first_passage(q,lam,mu,0,dmax=1800)[d-1]
                assert root**(d+q-1)-1e-9 <=ever<=root**d+1e-9
            print('PASS',q,name,'lambda',lam,'mu',mu,
                  'reference_hit',format(b,'.12g'),
                  'positive_drift',lam>q*mu)
    print('PASS: boundary and exponential-martingale checks')
if __name__=='__main__':main()
