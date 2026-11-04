#!/usr/bin/env python3
"""Kime R54: the R48 finite-simplex no-go does NOT rule out classical
continuous reversible dynamics. On continuous circle X=S1, deterministic
rotation phi -> phi+t is a nontrivial continuous group of stochastic
AUTOMORPHISMS of the infinite-dimensional space of probability measures.

For an ordinary density p(phi)=(1+a cos(phi-theta))/(2pi), |a|<1,
pushforward rotates its phase by t. The inverse is pushforward by -t,
is positive for every measure, and the pure delta(phi) extreme points
form a continuous S1 rather than a finite set.
A smooth classical wave/probability distribution is not a quantum theory.
"""
import numpy as np
from math import pi,cos,isclose
from scipy.integrate import quad

def density(phi,phase,a):
    return (1+a*np.cos(phi-phase))/(2*pi)

def main():
    a=.7
    checks=0
    for phase in (0,.3,1.5):
        for t in (0,.1,.5,1.5,5.9):
            # Exact positive probability and stochastic normalization
            y,err=quad(lambda p:density(p,phase+t,a),0,2*pi,epsabs=1e-12)
            assert abs(y-1)<1e-12
            # push-forward inverse rotation; check at nine test points
            for phi in np.linspace(-pi,pi,9):
                transformed=density(phi-t,phase,a)
                expected=density(phi,phase+t,a)
                assert abs(transformed-expected)<1e-13
                original=density(phi+t,phase+t,a)
                assert abs(original-density(phi,phase,a))<1e-13
                assert expected>0
                checks+=1
        # Local observable F(phi)=cos(phi); expectation = a*cos(phase)/2.
        f=lambda u,t:quad(lambda z: np.cos(z)*density(z,phase+t,a),0,2*pi)[0]
        assert abs(f(0,0)-a*cos(phase)/2)<1e-12
        assert abs(f(0,.5)-a*cos(phase+.5)/2)<1e-12
    print('PASS',checks,'density, pushforward, inverse and physical-effect checks')
    print('A continuous circle provides nontrivial classical reversible evolution.')
    print('NEG: R48 excludes only FIXED FINITE classical simplexes under stochastic inverses.')
    print('LIMIT: circle, real phase coordinate, density, and rotation law were imported.')
if __name__=='__main__':main()
