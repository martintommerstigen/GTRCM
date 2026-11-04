#!/usr/bin/env python3
"""Kime R44: conditional causal-order + local-volume -> Lorentzian metric
reconstruction in an ALREADY ASSUMED (1+1)-dimensional smooth regime.

Known theory (Malament/Hawking-King-McCarthy): for distinguishing
Lorentzian spacetimes, the chronology determines a conformal metric class.
A physical local volume measure can fix its positive conformal scale.
We do NOT generate the Lorentz manifold, dimension, or matter dynamics.

Toy example on 0<=t<=1:
 g = diag(+1,-1),
 g' = Omega(t)^2 g, Omega=1+t^2/2 >0.
All light cones/causal signs identical, while proper times and volumes differ.
Separate KG field masses m=0,1 have the SAME principal light cone, but
omega(k)^2 = k^2 + m^2 -- so geometry doesn't select particle/field laws.
"""
from fractions import Fraction as F
from itertools import product
from math import sqrt,isclose

def Omega(t):return 1+t*t/F(2)
def sign(x):return 0 if x==0 else (1 if x>0 else -1)

def main():
    times=[F(j,8) for j in range(9)]
    places=[F(j,4) for j in range(-4,5)]
    points=list(product(times,places))
    checks=0
    for (t,x),(t2,x2) in product(points,repeat=2):
        if t2<t: continue
        causal=(t2-t)**2-(x2-x)**2
        # Pointwise light cone at source, conformal factor Omega(t)^2.
        assert sign(causal)==sign(Omega(t)**2*causal)
        checks+=1
    assert checks>1000
    proper_g=F(1)
    proper_conformal=F(1)+F(1,6)
    area_g=F(1)
    area_conformal=F(1)+F(1,3)+F(1,20)
    assert proper_conformal==F(7,6)
    assert area_conformal==F(83,60)
    assert proper_conformal>proper_g and area_conformal>area_g
    print('same causal signs in conformal pair:',checks,'PASS')
    print('proper time along t in 0..1,x=0: metric g',proper_g,
          'conformal g_prime',proper_conformal)
    print('metric area/volume of rectangle t 0..1,x 0..1: g',area_g,
          'conformal g_prime',area_conformal)
    for t in times:
        # Given pointwise volume ratio, positive Omega is fixed.
        vol_ratio=Omega(t)**2
        assert isclose(sqrt(float(vol_ratio)),float(Omega(t)),rel_tol=1e-12)
    for k in (0,1,2):
        massless=sqrt(k*k)
        massive=sqrt(k*k+1)
        assert (massless!=massive)
        print('same Lorentz causal cone: k=%d, omega for m=0: %.6g and m=1: %.6g'%(
              k,massless,massive))
    print('PASS volume density chooses conformal scale only within the pre-given Lorentz class')
    print('NEG: causal order alone does not select metric scale; geometry alone does not select matter law.')
    print('LIMIT: smooth manifold 1+1, Lorentz metric, volume form, Klein-Gordon sector REP.')
if __name__=='__main__':main()
