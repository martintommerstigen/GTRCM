#!/usr/bin/env python3
"""Kime R96: continuity and composition recover a UNIQUE GENERATOR
from an ENTIRE short-time response semigroup, without counting small
'events' or claiming an ontological micro-time.

Model ASSUMED: R92 diffusion on circle, physical reference time t,
T_t f(theta) = E[f(theta_t)|theta0=theta].
For Fourier response f_k=e^{ik theta}, eigenvalue
T_t f_k / f_k=exp[(-D k²+i k v)t].
Generator defined by verified semigroup short-time consequence
L f_k = lim_{h->0}(T_h f_k-f_k)/h
      =(-D k²+i k v) f_k.
Thus in smooth cylinder coordinate representation
L=D d²/dtheta²+v d/dtheta.

The same FINITE unit-interval response T_1 admits aliases
v->v+2πm, but entire T_t for t>=0 fixes v,D if clock and response
family fixed. The chosen continuous generator encodes *how* probes
change, not a count of physical instantaneous atoms.

Under a linear clock re-description s=c t, numerical rates become
v_s=v/c, D_s=D/c. The ratio v/D is invariant under that clock rescale
when angle units are held fixed. No universal absolute clock rate is
derived from reality; chosen physical clock comparison remains needed.

Same semigroup does not prove that actual world is Markov nor that
this particular law is necessary. This is classical Feller semigroup
math, not novel foundational proof.
"""
from cmath import exp
from math import pi,isclose
import numpy as np

D=.5
V=2*pi
def eigen(k,t,v=V,d=D):
    return exp((-d*k*k+1j*k*v)*t)

def main():
    for k in (0,1,2,3,-1,-2):
        for s,t in ((0,.125),(.1,.3),(.01,1),(.7,2)):
            assert abs(eigen(k,s+t)-eigen(k,s)*eigen(k,t))<1e-12
    print('PASS semigroup composition T_{t+s}=T_t T_s in 24 complex checks')
    for k in (1,2,3):
        true=-D*k*k+1j*k*V
        print('mode k=',k,'true generator=',true)
        last=1e9
        for h in (1.,.5,.1,.05,.01,.001,.0001,.00001,.000001):
            quotient=(eigen(k,h)-1)/h
            err=abs(quotient-true)
            if h<=.1:
                assert err<last
            last=err
            print('  dt=',h,'finite-difference Lk=',quotient,
                  'abs error=',round(err,10))
        assert last<.0005
    # Stroboscopic alias: same full unit-time operator for all k,
    # different first-order generator.
    for k in range(-10,11):
        assert abs(eigen(k,1,v=V)-eigen(k,1,v=0))<1e-12
        if k==1:
            g0=-D
            g1=-D+1j*V
            assert abs(g0-g1)>6
    for scale in (.1,.5,2.,10.):
        assert isclose((V/scale)/(D/scale),V/D,rel_tol=1e-12)
        for u in (.1,1,3):
            # s=scale*t, operator for t=s/scale.
            k=1
            lhs=exp((1j*k*(V/scale)-(D/scale)*k*k)*u)
            rhs=eigen(k,u/scale)
            assert abs(lhs-rhs)<1e-12
    print('PASS under reference-clock rescalings, dimensionless v/D invariant')
    print('The rate of "change" is comparison-dependent, but full generator'
          ' is not a count of elementary microevents.')
    print('LIMIT: assumption of time-homogeneous strong-continuity semigroup'
          ' itself imports Markovianity, circle phase and reference clock.')
if __name__=='__main__':main()
