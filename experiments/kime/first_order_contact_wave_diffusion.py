#!/usr/bin/env python3
"""Kime R25: wave-like and diffusive laws from two first-order transports.

This exactly reprises Goldstein-Kac/telegrapher physics in an explicitly
assumed (x,t) regime, not a new derivation of spacetime or inertia/mass.
First-order balance on p+, p- with switching gamma and speed v.
rho = p+ + p-, J=v(p+ - p-).
Then rho_t + J_x=0, J_t+2 gamma J = -v^2 rho_x.
Eliminate J to obtain rho_tt+2 gamma rho_t=v^2 rho_xx.
Fourier mode lambda±=-gamma±sqrt(gamma²-v²k²).
Diffusion at small k D=v²/(2gamma); wave-like k>gamma/v.
"""
from cmath import sqrt
from math import isclose

def eigen(gamma,v,k):
    z=sqrt(gamma*gamma-v*v*k*k)
    return -gamma+z,-gamma-z

def main():
    gamma,v=1.,1.
    klist=[0,.01,.05,.1,.25,.5,.9,1.,1.5,2.,4.]
    for k in klist:
        a,b=eigen(gamma,v,k)
        for z in (a,b):
            assert abs(z*z+2*gamma*z+v*v*k*k)<1e-12,(k,z)
        if k>gamma/v:
            assert abs(a.real+gamma)<1e-12
            assert abs(a.imag)>0
        if 0<k<=.1:
            approx=-v*v*k*k/(2*gamma)
            assert abs((a.real-approx)/approx)<.003
        print('wave_number=%4g lambda_slow=%s lambda_fast=%s'%(k,str(a),str(b)))
    # The pair of first-order equations has the same dispersion relation
    # det([lambda+gamma+i v k,-gamma],[-gamma,lambda+gamma-i v k])=0
    print('PASS 22 exact roots across wave and diffusive regimes')
    print('D=v²/(2 gamma)=',v*v/(2*gamma))
    print('No fundamental second derivative was added; it is produced by eliminating J.')
    print('NEG: second derivative of density alone is NOT physical inertial mass.')
    print('LIMIT: spatial coordinate, clock, speed, first-order rate and local reversal were assumed.')
if __name__=='__main__':main()
