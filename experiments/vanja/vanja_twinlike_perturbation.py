#!/usr/bin/env python3
"""Vanja: generalized twinlike kink; perturbative non-identifiability.
L = X-U-kappa*(X+U)**(2*m), X=(phi_t**2-phi_x**2)/2.
The Lorentz-invariant model is an assumed effective REP, not GTRCM GEN.
Requires numpy and scipy; finite-energy background only, not global stability.
"""
import json
from math import gamma,pi,sqrt
import numpy as np
from scipy.integrate import quad

def sech(x): return 1/np.cosh(x)
def phi(x): return 4*np.arctan(np.exp(x))
def phip(x): return 2*sech(x)
def eta(x): return sech(x)*np.tanh(x)
def etap(x): return sech(x)*(1-2*np.tanh(x)**2)

def z(x,eps):
    f=phi(x)+eps*eta(x)
    fp=phip(x)+eps*etap(x)
    return -.5*fp**2 + 1-np.cos(f)

def delta_z(x): return -2*sech(x)**4
def coeff(m): return 2**(2*m)*sqrt(pi)*gamma(4*m)/gamma(4*m+.5)

def numerical(eps,m,kappa=.1):
    return kappa*quad(lambda x:z(x,eps)**(2*m),
                      -13,13,epsabs=1e-13)[0]

def main():
    x=np.linspace(-11,11,10001)
    background_max=float(np.max(np.abs(z(x,0))))
    dz_num=(z(x,1e-5)-z(x,-1e-5))/(2e-5)
    derivative_error=float(np.max(np.abs(dz_num-delta_z(x))))
    rows=[]
    for m in (1,2,3):
        val=quad(lambda x:delta_z(x)**(2*m),-13,13,epsabs=1e-13)[0]
        raw=[]
        for eps in (.04,.08,.12):
            gap=numerical(eps,m)
            raw.append(dict(eps=eps,energy_gap=gap,
                       normalized_coeff=gap/(.1*eps**(2*m))))
        rows.append(dict(m=m,first_difference_order=2*m,
                    predicted_coefficient=coeff(m),integral_coefficient=val,
                    relative_error=abs(coeff(m)-val)/val,finite_eps=raw))
    assert background_max<1e-12
    assert derivative_error<1e-7
    assert all(r['relative_error']<1e-10 for r in rows)
    print(json.dumps(dict(background_Z_max=background_max,
                linear_deltaZ_error=derivative_error,
                different_orders=rows),indent=2))
if __name__=="__main__": main()
