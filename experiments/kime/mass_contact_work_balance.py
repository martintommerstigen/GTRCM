#!/usr/bin/env python3
"""Kime R60. If an interaction-born mass gap changes in time, that
does not create free energy. Under a time-dependent assumed scalar
difference-coupling kappa(t), the instantaneous field energy obeys
 E=1/2(v1²+v2²)+kappa(t)/2*(phi1-phi2)²,
 dE/dt=kappa'(t)/2*(phi1-phi2)².

For kappa(t)=k0+alpha*t (externally controlled work protocol),
mode m_relative²(t)=2kappa(t) grows. Numerically integrate 2-field
equations and accumulated input work W and verify E(t)-E(0)=W(t).
This is a standard non-autonomous Lagrangian identity, not a
spontaneous GTRCM first-contact generation mechanism.
"""
from scipy.integrate import solve_ivp
from math import isclose

def trial(rate):
    k0=.25
    t_end=5.
    def kappa(t):return k0+rate*t
    def ode(t,z):
        f1,f2,v1,v2,W=z
        contrast=f1-f2
        return [v1,v2,-kappa(t)*contrast,kappa(t)*contrast,
                rate*contrast*contrast/2]
    initial=(1.,0.,0.,0.,0.)
    def energy(t,z):
        f1,f2,v1,v2,_=z
        return (v1*v1+v2*v2)/2+kappa(t)*(f1-f2)**2/2
    E0=energy(0,initial)
    sol=solve_ivp(ode,(0,t_end),initial,rtol=1e-11,atol=1e-12,
                  dense_output=True,max_step=.01)
    maxerror=0
    for j in range(101):
        t=t_end*j/100
        z=sol.sol(t)
        error=abs(energy(t,z)-E0-z[4])
        maxerror=max(maxerror,error)
        assert error<5e-9,(rate,t,error)
    end=sol.y[:,-1]
    assert isclose(energy(t_end,end)-E0,end[4],rel_tol=1e-9,abs_tol=1e-9)
    assert end[4]>=-1e-10
    print('kappa rate',rate,
          'mass² relative mode start/end',2*k0,2*kappa(t_end),
          'initial E',E0,'final E',energy(t_end,end),
          'injected work',end[4],
          'max balance error',maxerror)

def main():
    for r in (0,.1,.3,1):
        trial(r)
    print('PASS 404 sampled exact-work identity numerical checks')
    print('RELATIONAL gap created/increased by coupling is paid for by actual'
          ' external control work in this time-dependent Lagrangian.')
    print('LIMIT: second-order kinetic term, global time and external'
          ' actuation schedule are ALREADY ASSUMED.')
if __name__=='__main__':main()
