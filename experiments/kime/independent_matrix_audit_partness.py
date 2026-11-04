#!/usr/bin/env python3
"""Kime R36: independently construct joint CTMC and audit R35 with matrix exp.

Also rederive R31 stationary currents via left null eigenvector. Distinct
algorithms from Fraction enumeration and manual probability formulas.
"""
import numpy as np
from scipy.linalg import expm
from math import exp,isclose

def pairgenerator(c):
    Q=np.zeros((4,4))
    for state in range(4):
        Q[state,state ^ 2] = 1-c
        Q[state,state ^ 1] = 1-c
        Q[state,state ^ 3] = c
        Q[state,state] = -(2-c)
    return Q

def ringgenerator(a,b):
    Q=np.zeros((4,4))
    for i in range(4):
        Q[i,(i+1)%4]=a
        Q[i,(i-1)%4]=b
    np.fill_diagonal(Q,-np.sum(Q,axis=1))
    return Q

def main():
    counter=0
    for c in (0,.25,.75,1):
        Q=pairgenerator(c)
        for t in (.02,.1,.5,1,3):
            E=expm(Q*t)
            assert np.allclose(E.sum(axis=1),1)
            for i in range(4):
                for flip_bit in (1,2):
                    p=sum(E[i,j] for j in range(4) if bool((i^j)&flip_bit))
                    expected=(1-exp(-2*t))/2
                    assert abs(p-expected)<1e-12,(c,t,p,expected)
                    counter+=1
                parity=sum(E[i,j] for j in range(4) if bin(i^j).count('1')%2==1)
                expected=(1-exp(-4*(1-c)*t))/2
                assert abs(parity-expected)<1e-12,(c,t,parity,expected)
                counter+=1
    assert counter==4*5*4*3
    for a,b in ((4,1),(1,4)):
        Q=ringgenerator(a,b)
        w,v=np.linalg.eig(Q.T)
        k=int(np.argmin(abs(w)))
        p=np.real(v[:,k])
        p=p/p.sum()
        assert np.allclose(p,np.ones(4)/4)
        J=p[0]*Q[0,1]-p[1]*Q[1,0]
        assert isclose(J,(a-b)/4,abs_tol=1e-13)
        assert np.max(np.abs(p@Q))<1e-13
        print('ring independent stationary eigensolver: a,b,J=',a,b,J)
    print('PASS: independent SciPy matrix exponential tests',counter)
    print('Marginal evolution in every joint law: 1/2 (1-exp(-2t))')
    print('Joint parity evolution: 1/2 (1-exp(-4(1-c)t))')
    print('Continuity and asymmetry alone do not determine joint coupling c.')
if __name__=='__main__':main()
