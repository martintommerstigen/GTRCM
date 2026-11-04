#!/usr/bin/env python3
"""Kime R75: 2 continuously driven stochastic contacts induce an AREA
response with different scaling exponent and operational Q=4.

Already assumed Heisenberg diffusion with continuous (a.s.) Brownian
driver W1,W2 and stochastic Levy area:
dX=dW1, dY=dW2,
dZ=(X o dW2 - Y o dW1)/2.
X_t,Y_t scale ~ t^(1/2); Z_t scales ~t, with VarZ=t²/4 in
Stratonovich convention (same here as Ito: W1 independent W2).
The sublaplacian 0.5(A²+B²) is formally symmetric w.r.t Haar volume,
even though [A,B] !=0. Thus order-asymmetric controls need NOT create
a thermodynamic arrow. The heat kernel scales as t^(-Q/2)=t^-2,
conditional on assumed Heisenberg hypoelliptic diffusion smooth density.

Numerically use a discretized stochastic-area scheme; verify moment
and pathwise Brownian scaling coupling, not continuum theorem. No
derivation of time, Brownian randomness or physical dimensions from P0.
"""
import numpy as np
from math import isclose

def integrate(dx,dy):
    npaths=len(dx)
    x=np.zeros(npaths);y=np.zeros(npaths);z=np.zeros(npaths)
    for j in range(dx.shape[1]):
        ddx=dx[:,j];ddy=dy[:,j]
        z += (x*ddy-y*ddx)*.5
        x += ddx
        y += ddy
    return x,y,z

def main():
    npaths=20000;steps=256;dt=1/steps
    rng=np.random.default_rng(20261104)
    dx=rng.normal(scale=np.sqrt(dt),size=(npaths,steps))
    dy=rng.normal(scale=np.sqrt(dt),size=(npaths,steps))
    X,Y,Z=integrate(dx,dy)
    vx,vy,vz=np.var(X),np.var(Y),np.var(Z)
    theoretical_z=(steps-1)/(4*steps)
    assert abs(vx-1)<.08,(vx,vy,vz)
    assert abs(vy-1)<.08,(vx,vy,vz)
    assert abs(vz-theoretical_z)<.035,(vz,theoretical_z)
    print("T=1 empirical variance X,Y,Z:",vx,vy,vz)
    print("discrete exact Var(Z):",theoretical_z,"continuous limiting Var(Z)=1/4")
    for s in (2,3):
        x,y,z=integrate(s*dx,s*dy)
        assert np.max(abs(x-s*X))<1e-10
        assert np.max(abs(y-s*Y))<1e-10
        assert np.max(abs(z-s*s*Z))<1e-10
        print("T_scaled=",s*s,
              "empirical Var X,Y,Z:",np.var(x),np.var(y),np.var(z),
              "expected scaling factors:",s*s,s*s,s**4)
    print("PASS 20000 simulated coupled continuous-path approximants and scale identities")
    print("Formal L=(A²+B²)/2 symmetric w.r.t Lebesgue/Haar, while [A,B]=partial_z.")
    print("NEG: noncommutative order alone does NOT imply stochastic entropy production arrow.")
    print("LIMIT: R3, 2 Wiener drivers, Ito/Stratonovich rules, control metric assumed.")
if __name__=='__main__':main()
