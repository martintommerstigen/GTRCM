#!/usr/bin/env python3
"""Kime R102: continuous physical-model fields can have BOTH exact
finite causal cones and instantaneous nonzero tails, depending on
which local physical evolution law is selected.

Choose identical smooth compact-support initial probe shape f(x)>0
for |x|<a, f=0 for |x|>=a, with
f(x)=exp(-1/(1-(x/a)^2)).
Take a=.5, physical comparison point R=5, initial velocity=0,
and use external reference time t.

A) Hyperbolic WAVE (nondispersive c=1):
   u_tt=c² u_xx, u(x,0)=f(x), u_t(x,0)=0.
   u(R,t) = [f(R-ct)+f(R+ct)]/2 by d'Alembert.
   So u(R,t)=0 EXACTLY for 0<=t< (R-a)/c=4.5;
   at t=5, u(R,5)=e^-1/2>0.

B) Parabolic HEAT/DIFFUSION (D=.5):
   u_t=D u_xx, u(x,0)=f(x).
   u(R,t)=Integral_{-a}^{a}
      f(y) exp(-(R-y)^2/(4 D t)) / sqrt(4piDt) dy,
   strictly >0 for every t>0 because integrand strictly >0
   on a nonzero interval. At t=.5 it is tiny but positive.
   No finite absolute signal cone inside the mathematical HEAT PDE.
   This effective PDE is NOT relativistic microcausal; use as a
   mathematical countermodel, NOT claim faster-than-light signals.

Both are continuous-time and continuous-space and have no assumed
elementary microevent, but genuinely different conditional physical
laws and causal access behavior. These assumed PDE and metric/clock
do NOT prove P0's continuity or nested universes exist.
"""
from math import exp,sqrt,pi,isclose
from scipy.integrate import quad

A=.5; R=5.; C=1.; D=.5

def bump(x):
    if abs(x)>=A:return 0.
    return exp(-1/(1-(x/A)**2))

def wave(t):
    return .5*(bump(R-C*t)+bump(R+C*t))

def heat(t):
    assert t>0
    # Strict mathematical positivity: f>0 on (-A,A),
    # Gaussian kernel>0 for all finite R,y,t>0.
    scale=sqrt(4*pi*D*t)
    def f(y):
        return bump(y)*exp(-(R-y)**2/(4*D*t))/scale
    result,err=quad(f,-A,A,epsabs=1e-30,epsrel=1e-10,limit=200)
    return result,err

def main():
    threshold=(R-A)/C
    for t in (0.,.001,.01,.1,.5,1,2,4,4.49999):
        assert wave(t)==0.,(t,wave(t))
    assert isclose(wave(5),.5*exp(-1),rel_tol=1e-15)
    print('wave exact silent until t>=',threshold,
          'wave(t=5)=',format(wave(5),'.12g'))
    for t in (.2,.5,1,2,5):
        g,err=heat(t)
        assert g>0,(t,g)
        print('t=',t,'wave(R,t)=',format(wave(t),'.12g'),
              'heat(R,t)=',format(g,'.9e'),
              'numeric error estimate',format(err,'.3e'))
    # Positivity at extremely small t can be shown symbolically via
    # integrand >0, not by floating point evaluation (which underflows).
    print('Proof: f(y)>0 on (-a,a), Gaussian kernel>0 for every t>0 => heat(R,t)>0.')
    print('PASS continuous hyperbolic exact-cone vs continuous parabolic positive-tail')
    print('NEG: continuity + locality do not select unique causal behavior.')
    print('LIMIT: both continuum field equations, clocks, source shape,'
          ' comparison geometry and propagation constants assumed.')
if __name__=='__main__':main()
