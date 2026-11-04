#!/usr/bin/env python3
"""Kime R92: continuous, almost-surely continuous-path physical-model
counterexample to imposing discrete 'microevents' on GTRCM.

ASSUMED stochastic physics: S1 circle theta in R/2pi Z, selected
continuous external clock t and constant diffusion D>0.
Two distinct Brownian drift processes
 dtheta = v dt + sqrt(2D) dW mod 2pi, v0=0,v1=2pi/Delta,
with Delta=1. Paths on the circle are CONTINUOUS, not jump lists.

For every theta0 and every sampled integer time m*Delta,
 Fourier conditional moment
 E[e^(ik theta_t)|theta0] = exp(ik theta0) exp[(ikv-Dk²)t]
is IDENTICAL for v0 and v1, for ALL integer k.
Consequently the complete joint law of all angle records at arbitrary
integer times agrees under both processes.

At half a sample, conditional densities are shifted by pi, and
 E[e^i(theta_half-theta0)] differs in sign.
Their stationary density is IDENTICAL uniform at every time, but
steady probability current J=v/(2pi) differs 0 vs 1/Delta.
Under standard overdamped even-coordinate thermodynamic convention
 EPR=integral J²/(D rho)dtheta=v²/D, nonzero in drift case.
This EPR interpretation assumes a physical bath, correct time-reversal
parities and Einstein thermodynamic structure; not derived by GTRCM.

We compute wrapped-normal density numerically via Fourier series and
integrate total variation to demonstrate an ACTUAL distinguishing probe.
Mathematics is known stochastic diffusion/stroboscopic aliasing,
NOT an original physical cosmological claim. No smallest event needed,
but circle, phase, diffusion and clock are explicit REP.
"""
import numpy as np
from math import pi,exp
from scipy.integrate import simpson
from scipy.linalg import expm

D=.5
DELTA=1.
V0=0.
V1=2*pi/DELTA

def kernel(x,t,v,K=40):
    k=np.arange(1,K+1,dtype=float)[:,None]
    # x shape (1,N)
    return (1+2*np.sum(np.exp(-D*t*k*k)*np.cos(k*(x[None,:]-v*t)),
                       axis=0))/(2*pi)

def main():
    # No simulated stochastic events are needed for exact Fourier law.
    for k in range(-20,21):
        for t in (1.,2.,3.,10.):
            f0=np.exp((1j*k*V0-D*k*k)*t)
            f1=np.exp((1j*k*V1-D*k*k)*t)
            assert abs(f0-f1)<1e-12,(k,t)
    x=np.linspace(-pi,pi,16001)
    for t in (.5,1.,2.):
        p=kernel(x,t,V0)
        q=kernel(x,t,V1)
        assert abs(simpson(p,x=x)-1)<2e-7
        assert abs(simpson(q,x=x)-1)<2e-7
        assert min(p)>-1e-12 and min(q)>-1e-12
        TV=.5*simpson(abs(p-q),x=x)
        print('t=',t,'wrapped transition-kernel TV:',f'{TV:.12f}')
        if t==.5:assert TV>.94
        if t in (1.,2.):assert TV<1e-11
    # Stationarity is compatible with fast circulation.
    for drift in (V0,V1):
        current=drift/(2*pi)
        epr=drift*drift/D
        stat_density=1/(2*pi)
        print('drift',f'{drift:.12f}',
              'stationary density',f'{stat_density:.12f}',
              'stationary probability current',f'{current:.12f}',
              'conditional steady EPR',f'{epr:.12f}')
    assert V0!=V1 and V1/(2*pi)==1.
    # distinguishing correlation with the smallest nontrivial Fourier mode
    for t in (.5,1.):
        c0=np.exp((-D+1j*V0)*t)
        c1=np.exp((-D+1j*V1)*t)
        print('t=',t,'E exp(i(theta_t-theta0)) v0=',c0,'v1=',c1)
        if t==.5:assert abs(c0+c1)<1e-13
        else:assert abs(c0-c1)<1e-13
    print('PASS continuous-path diffusion aliases every integer-time joint sample'
          ' despite different physical stationary currents and phase histories.')
    print('NEG: a stationary distribution need not be slow change or no change.')
    print('LIMIT: Brownian diffusion and circle are a model, not GTRCM GEN.')
if __name__=='__main__':main()
