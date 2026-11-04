#!/usr/bin/env python3
"""Kime R97: no finite dyadic observation depth chooses 'smallest
microevent' or an absolute upper winding rate.

ASSUME continuous circle diffusion of R92:
  dtheta=v dt+sqrt(2D)dW mod 2pi, D=.5,
sampled on finite dyadic time grid t=j/2^k for j=0..2^k.

For each k, law v0=0 and infinitely many laws
v_m=2pi m * 2^k have IDENTICAL conditional transition kernels
(and all joint grid probabilities) because each grid step rotates
exactly 2pi m. Yet at half the dyadic step t=1/2^(k+1)
drift v_1 rotates by pi; the kernels differ.
The 'micro' below a microscope's resolution is an unobserved alias,
not an automatically existing physical event grain.

With an independently physically justified upper bound |v|<Vmax,
one can refine k until 2pi*2^k>Vmax; the ONE PARTICULAR family
of drift aliases is then excluded. This does NOT establish uniqueness
against arbitrary non-Markov, time-varying or source-confounded laws.

At exact countably dense times, and assuming a.s. continuous sample
paths on a fixed separable target space, finite-dimensional laws
determine the C([0,T]) path law by rational-time evaluation generating
its Borel sigma algebra. This is a known mathematics theorem not
computer-proven by this finite script. Real devices never take
infinitely dense exact measurements; no extra physical omniscience.

"""
from math import pi,exp,cos,sin,isclose
import numpy as np
from scipy.integrate import simpson

D=.5
def mode(k,t,v):
    return np.exp((-D*k*k+1j*k*v)*t)
def density(x,t,v,M=60):
    n=np.arange(1,M+1,dtype=float)[:,None]
    return (1+2*np.sum(np.exp(-D*t*n*n) *
                       np.cos(n*(x[None,:]-v*t)),axis=0))/(2*pi)

def main():
    x=np.linspace(-pi,pi,12001)
    checks=0
    for depth in range(0,9):
        dt=1/(1<<depth)
        alias=2*pi/dt
        for j in range(1,(1<<depth)+1):
            t=j*dt
            for k in (1,2,3,5):
                assert abs(mode(k,t,0)-mode(k,t,alias))<1e-11
                checks+=1
        th=dt/2
        # At any fixed depth, selected DIFFERENT continuous paths
        # agree on all grid points but differ at one higher resolution.
        for k in (1,3):
            assert abs(mode(k,th,0)+mode(k,th,alias))<1e-10
        if depth<=4:
            p=density(x,th,0)
            q=density(x,th,alias)
            tv=.5*simpson(abs(p-q),x=x)
            assert tv>.9
        else:
            tv=None
        print('depth',depth,'resolution',dt,'hidden drift',round(alias,5),
              'first new half-step=',th,'half-grid TV',
              round(tv,9) if tv is not None else 'not numerically integrated')
    assert checks==4*(2**9-1)
    print('PASS',checks,'exact Fourier-mode full-grid coincidence checks')
    print('FOR ALL finite depths: nonzero drift aliases exist with same grid records')
    print('UNBOUNDED angular velocity requires an extra physical energy/clock constraint.')
    print('MATHEMATICAL BOUNDARY: dense-time fdd + path continuity determine path law')
    print('LIMIT: path space, Markov diffusion, exact clock and angular coordinate assumed')
if __name__=='__main__':main()
