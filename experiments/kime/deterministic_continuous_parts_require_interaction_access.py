#!/usr/bin/env python3
"""Kime R43: a deterministic C1 vector field, if each coordinate's full
autonomous response law is exact for EVERY full preparation, is necessarily
coordinate-decoupled. This is a simple conditional observation:
 dxi/dt = b_i(x); if histories of xi depend only on xi, then b_i(x)
 can depend only on xi. Its full vector field is then the product of
 one-coordinate laws. Coupled systems must reveal some hidden dependence
 or fail exact standalone closure under some preparation.

Also illustrates one true n-way smooth interaction term kappa product(x_j)
which is visible to ONE coordinate's immediate derivative if all other
coordinates are appropriately prepared. A finite code test of the failure.
This doesn't prove real human/Gaia delheter have exact standalone laws.
"""
from itertools import product
from fractions import Fraction as F

def flow_derivative(x,k):
    n=len(x)
    return tuple(-F(i+1,5)*x[i]+k*__import__("math").prod(x[j] for j in range(n) if j!=i)
                 for i in range(n))

def main():
    cases=0
    k=F(1,3)
    for n in range(3,9):
        x=tuple([F(1)]*n)
        y=list(x);y[1]=F(-1);y=tuple(y)
        assert x[0]==y[0]
        dx=flow_derivative(x,k)[0]
        dy=flow_derivative(y,k)[0]
        assert dx-dy==2*k
        assert flow_derivative(x,F(0))[0]==flow_derivative(y,F(0))[0]
        for i in range(n):
            for sign in (-1,1):
                z=list(x)
                z[i]=F(sign)
                # for any hidden coordinate j≠i, change its sign:
                j=(i+1)%n
                w=list(z);w[j]=-w[j]
                assert z[i]==w[i]
                assert flow_derivative(z,k)[i]!=flow_derivative(w,k)[i]
                cases+=1
        print('n=',n,'same coordinate x0=1 but different immediate d(x0)/dt',dx,dy)
    print('PASS',cases,'dependent coordinate checks under contrasted hidden preparation')
    print('CONDITIONAL: C1 deterministic exact 1D autonomous closure for ALL preparations'
          ' forces no dynamical cross-dependence in represented coordinates.')
    print('LIMIT: x, t, smooth vector field, unique deterministic continuation REP.')
if __name__=='__main__':main()
