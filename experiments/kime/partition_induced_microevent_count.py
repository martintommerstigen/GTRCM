#!/usr/bin/env python3
"""Kime R94: a given continuous physical trajectory does not have a
canonical COUNT of 'microevents' merely by resolving finer samples.

For a smooth path x(t)=t on [0,1], a partition into N bins has N
recorded changes (each nonzero), and absolute variation sum |Δx|=1
for every N; quadratic variation sum (Δx)^2=1/N -> 0.

For a Brownian model sample path (D=.5 so Var increment=Δt), refined
dyadic partitions have increasing absolute variation (in expectation
sqrt(2N/pi)), yet quadratic variation approaches 1. The Brownian path
itself is a.s. continuous, even though rough and infinite total
variation. The refinement does not reveal discrete elementary
occurrences; it changes the observational counting procedure.

A deterministic fast rotating circle theta(t)=2π t has identical
endpoints at t=0 and t=1, but one whole finite change in its lifted
continuation. Counting observed state changes from integer samples
gives zero while half-time samples reveal difference.

Model assumptions: smooth x, Wiener paths, selected clock/coordinates,
resolution and threshold. Known variation theory; not a physical
GTRCM GEN nor proof that all nature is Brownian.
"""
import numpy as np
from math import pi,sqrt
def main():
    rng=np.random.default_rng(20261104)
    NMAX=1<<17
    dW=rng.normal(size=NMAX)/sqrt(NMAX)
    W=np.r_[0,np.cumsum(dW)]
    ns=(1,2,4,8,16,32,64,128,256,512,1024,2048,4096,8192,16384,32768,65536,131072)
    rows=[]
    for n in ns:
        x=np.linspace(0,1,n+1)
        dx=np.diff(x)
        smoothV1=np.sum(abs(dx))
        smoothV2=np.sum(dx*dx)
        b=W[::(NMAX//n)]
        dw=np.diff(b)
        brownV1=float(np.sum(abs(dw)))
        brownV2=float(np.sum(dw*dw))
        assert abs(smoothV1-1)<1e-12
        assert abs(smoothV2-1/n)<1e-12
        assert len(dw)==n
        rows.append((n,brownV1,brownV2))
        if n in (1,4,16,64,256,1024,4096,16384,65536,131072):
            print('bins=',n,
                  'smooth physical V1=',round(smoothV1,9),
                  'smooth V2=',round(smoothV2,9),
                  'Brownian V1=',round(brownV1,8),
                  'Brownian V2=',round(brownV2,8))
    assert rows[-1][1]>rows[7][1]*8
    assert abs(rows[-1][2]-1)<.025
    assert rows[-1][1]>200
    # exactly no sampled displacement for one full rotation
    angles=[(2*pi*t)%(2*pi) for t in (0,1)]
    assert abs(angles[0]-angles[1])<1e-12
    halfway=[(2*pi*t)%(2*pi) for t in (0,.5,1)]
    assert halfway[1]==pi
    print('Brownian expected V1 for N bins grows sqrt(2N/pi);'
          ' measured V1(Nmax)=',round(rows[-1][1],6),
          'theory=',round(sqrt(2*NMAX/pi),6))
    print('PASS nested samples of SAME continuous numerical path, no canonical event count')
    print('LIMIT: Brownian realizations do not supply ontological event grains.')
if __name__=='__main__':main()
