#!/usr/bin/env python3
"""Kime R29: independent direct matrix-exponential audit of R26 and R27.

Unlike R26 uniformization, builds a 6x6 CTMC generator in NumPy directly
and uses SciPy expm to compare continuous-time observation probabilities.
Physical clock, six states, generator, gate and heat interpretation REP.
"""
import numpy as np
from scipy.linalg import expm
from math import exp,log

def qmatrix(a,b,e,delta=0):
    q=np.zeros((6,6),dtype=float)
    for m in range(2):
        for p in range(3):
            i=3*m+p
            q[i,3*m+(p+1)%3] += a
            q[i,3*m+(p-1)%3] += b
            q[i,3*(1-m)+p] += e+(delta if p==0 else 0)
            q[i,i]=-np.sum(q[i])
    return q

def main():
    trials=0
    maxerr=0.
    for a,b in ((4,1),(2.5,2.5),(4.9,.1),(4.99,.01)):
        Q=qmatrix(a,b,.5)
        pi=np.ones(6)/6
        assert np.allclose(pi@Q,0)
        for t in (.01,.1,1,4,10):
            P=expm(Q*t)
            assert np.allclose(P.sum(axis=1),1)
            for m in range(2):
                for p in range(3):
                    i=3*m+p
                    p_same=float(np.sum(P[i,3*m:3*m+3]))
                    expected=(1+exp(-t))/2 # since 2 eps = 1
                    maxerr=max(maxerr,abs(p_same-expected))
                    assert abs(p_same-expected)<1e-11
                    trials+=1
    print('DIRECT matrix exponential macro tests:',trials,'PASS')
    print('max absolute macro probability error',f'{maxerr:.3g}')

    Q=qmatrix(4,1,.5,delta=1)
    T=Q[:3,:3]
    v=np.ones(3)/3
    one=np.ones(3)
    def survival_hazard(t):
        M=expm(T*t)
        S=float(v@M@one)
        Sdot=float(v@M@T@one)
        return S,-Sdot/S
    h0=(.5+1/3)
    slope=-2/9
    assert abs(survival_hazard(0)[1]-h0)<1e-12
    dt=1e-5
    num_slope=(survival_hazard(dt)[1]-survival_hazard(-dt)[1])/(2*dt)
    assert abs(num_slope-slope)<1e-8,(num_slope,slope)
    print('gate survival/hazard:')
    for t in (0,.1,.5,1,3):
        S,h=survival_hazard(t)
        print(f'  t={t:g}: survival={S:.12f}, hazard={h:.12f}')
    print('analytic initial hazard slope',slope,'numeric',num_slope)
    print('PASS: independent continuous-time audit of exact closure and probe-induced memory')
if __name__=='__main__':main()
