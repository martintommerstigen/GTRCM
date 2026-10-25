#!/usr/bin/env python3
"""Exact identities and independent numerical checks for selected SR flow masses.
Known conditional relativistic physics, NOT GTRCM ontology or experimental data.
Requires NumPy. Randomized checks use a reproducible fixed seed.
"""
import numpy as np
from math import sqrt

def mass(E,n):
    E=np.array(E,float); n=np.array(n,float)
    assert np.all(E>=0) and np.allclose(np.linalg.norm(n,axis=1),1)
    energy=E.sum(); p=(E[:,None]*n).sum(axis=0)
    scalar=energy*energy - p@p
    pair=(E[:,None]*E[None,:]*(1-n@n.T)).sum()
    assert np.isclose(scalar,pair,rtol=1e-12,atol=1e-9)
    return float(sqrt(max(0.,scalar)))

def boost(E,n,beta):
    E=np.asarray(E,float); n=np.asarray(n,float); gam=1/sqrt(1-beta**2)
    p=E[:,None]*n
    Ee=gam*(E-beta*p[:,0])
    pp=p.copy(); pp[:,0]=gam*(p[:,0]-beta*E)
    assert np.allclose(np.linalg.norm(pp,axis=1),Ee)
    return Ee,pp/Ee[:,None]

def main():
    xy=np.array([[1,0,0],[0,1,0]])
    assert abs(mass([2,2],xy)-2*sqrt(2))<1e-12
    opposite=np.array([[1,0,0],[-1,0,0]])
    assert abs(mass([2,2],opposite)-4)<1e-12
    same=np.array([[1,0,0],[1,0,0]])
    assert mass([2,3],same)==0
    rng=np.random.default_rng(20261026)
    n=rng.normal(size=(25,3)); n/=np.linalg.norm(n,axis=1)[:,None]
    E=rng.uniform(.2,1.7,size=25)
    M=mass(E,n)
    # Arbitrary partition into many collinear substreams changes no physical P.
    Mref=mass(np.repeat(E/13,13),np.repeat(n,13,axis=0))
    assert abs(M/Mref-1)<1e-12
    Eb,nb=boost(E,n,.61)
    assert abs(M/mass(Eb,nb)-1)<1e-12
    # Two observed null slopes determine a Lorentzian quadratic form up to scale.
    sp,sm,A=2.0,-3.0,1.7
    g=np.array([[A*sp*sm,-A*(sp+sm)/2],[-A*(sp+sm)/2,A]])
    assert abs(np.array([1,sp])@g@np.array([1,sp]))<1e-12
    assert abs(np.array([1,sm])@g@np.array([1,sm]))<1e-12
    assert np.isclose(np.linalg.det(g),-A*A*(sp-sm)**2/4)
    print("PASS: mass-angle identity, arbitrary subdivision, Lorentz boost, 1+1 null cones")
    print("random example M*c^2 (energy units):",M)

if __name__=="__main__": main()
