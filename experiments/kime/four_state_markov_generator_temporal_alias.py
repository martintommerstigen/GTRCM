#!/usr/bin/env python3
"""Kime R93: even GIVEN jump-event atoms, discrete-time samples cannot
always infer their microscopic rates, clock direction or entropy production.

4-state biased clockwise/counterclockwise nearest-neighbor CTMC ring:
 Q[a,b]_{i,i+1}=a; Q_{i,i-1}=b; Q_{ii}=-(a+b).
At Δ=1 choose s=a+b=6.3:
 balanced Q0: a=b=s/2, clockwise current=0, detailed balance.
 cycling Q1: a=(s+2π)/2,b=(s−2π)/2>0, nonzero stationary current
 and positive stationary entropy production (a−b) log(a/b).

Circulant eigenvalues (k=0,1,2,3) are:
  0, -s+ i(a−b), -2s, -s−i(a−b)
(up to orientation).
Q0 imag=0, Q1 imag=±2π. Thus exp(Q0*integer)
== exp(Q1*integer) for all positive integer times, all initial
distributions, ALL discrete-time joint histories.
At t=0.5, k=1 modes differ by phase π, sampled transition differs.
There is no unique CTMC generator even when one posits fixed discrete
states and memoryless Poisson jumps. Entropy production (standard
Markov path-level stochastic thermodynamic convention) is hidden by
unit-time sampling: sampled matrix exp Q is symmetric for both Q.

This is a constructed special case of KNOWN Markov embedding
non-uniqueness, not a new theorem nor a proof that actual physical
nature consists of microscopic jumps. For GTRCM, posit 'microevents'
is an additional represented model choice, not a neutral solution.
"""
import numpy as np
from math import pi,exp,log,isclose
from scipy.linalg import expm

S=6.3
A0=B0=S/2
A1=(S+2*pi)/2
B1=(S-2*pi)/2

def generator(a,b):
    assert a>0 and b>0
    Q=np.zeros((4,4))
    for i in range(4):
        Q[i,(i+1)%4]=a
        Q[i,(i-1)%4]=b
        Q[i,i]=-(a+b)
    return Q

def epr(a,b):
    return (a-b)*log(a/b) if not isclose(a,b) else 0.

def main():
    Q0=generator(A0,B0)
    Q1=generator(A1,B1)
    assert np.max(abs(Q0-Q1))>3
    assert np.allclose(Q0.sum(axis=1),0)
    assert np.allclose(Q1.sum(axis=1),0)
    assert np.allclose(Q0.sum(axis=0),0)
    assert np.allclose(Q1.sum(axis=0),0)
    for t in (1,2,3,4,10):
        p0=expm(t*Q0);p1=expm(t*Q1)
        assert np.max(abs(p0-p1))<1e-12
        assert np.max(abs(p0-p0.T))<1e-12
        assert np.max(abs(p1-p1.T))<1e-12
        print('sample time',t,'max transition difference',np.max(abs(p0-p1)))
    p0=expm(.5*Q0)[0]
    p1=expm(.5*Q1)[0]
    tv=.5*sum(abs(p0-p1))
    theory=exp(-S*.5)
    assert isclose(tv,theory,rel_tol=2e-13)
    print('half sample time .5, transition TV=',format(tv,'.12f'),
          'exact prediction exp(-S/2)=',format(theory,'.12f'))
    print('Q0 clockwise/counter rates:',A0,B0,
          'current per edge',(A0-B0)/4,
          'stationary EPR',epr(A0,B0))
    print('Q1 clockwise/counter rates:',A1,B1,
          'current per edge',(A1-B1)/4,
          'stationary EPR',epr(A1,B1))
    assert epr(A1,B1)>0 and epr(A0,B0)==0
    assert np.max(abs(expm(.5*Q0)-expm(.5*Q1)))>.01
    print('PASS same all integer-time Markov transitions and joint records,'
          ' different continuous generator, current, irreversible path law.')
    print('LIMIT: CTMC jump model deliberately assumes event atoms and states;'
          ' continuous-path R92 gives stronger non-atomistic instance.')
if __name__=='__main__':main()
