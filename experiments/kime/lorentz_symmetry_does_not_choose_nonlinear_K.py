#!/usr/bin/env python3
"""Kime R61: even local Lorentz covariance, energy positivity, no bare
mass, and time-reversal invariance do NOT select one physical dynamics.

Assume same 1+1 Minkowski scalar field phi:
 L_lambda=1/2 (partial_mu phi)^2 - lambda*phi^4/4, lambda>=0.
The free lambda=0 and interacting lambda>0 sectors are massless
about phi=0, local, Lorentz scalar, time-reversal invariant and
possess positive classical energy. Restrict spatially homogeneous
solutions: phi''=-lambda*phi^3. Identical phi(0)=0,phi'(0)=v give
identical derivatives through fourth order but different fifth:
 phi^(5)(0)=-6 lambda v^3, coefficient of t^5 = -lambda v^3/20.
This is well-known field theory/ODE, not GTRCM GENERATION.
"""
import numpy as np
from scipy.integrate import solve_ivp

def solve(lam,v):
    return solve_ivp(lambda t,y:(y[1],-lam*y[0]**3),
                     (0,2),(0.,v),rtol=2e-12,atol=2e-13,
                     max_step=.002,dense_output=True)

def main():
    v=.7;lam=.4
    free=solve(0,v)
    interacting=solve(lam,v)
    for t in (.05,.1,.2,.3):
        a=free.sol(t)[0];b=interacting.sol(t)[0]
        assert abs(a-v*t)<1e-12
        scaled=(a-b)/t**5
        expected=lam*v**3/20
        assert abs(scaled-expected)/expected < .002,(t,scaled,expected)
        print('t',t,'free phi',f'{a:.12f}','interacting',f'{b:.12f}',
              'difference/t^5',f'{scaled:.12g}',
              'predicted',f'{expected:.12g}')
    # Independent local energy conservation check.
    for sol,k in ((free,0.),(interacting,lam)):
        E0=v*v/2
        for t in np.linspace(0,2,101):
            phi,p=sol.sol(t)
            E=p*p/2+k*phi**4/4
            assert abs(E-E0)<1e-9,(k,t,E,E0)
    print('PASS: 202 energy constraints and 4 asymptotic response checks')
    print('Both have same zero-field mass m²=V_second(0)=0, same'
          ' wave principal symbol and same relativistic symmetry.')
    print('NEG: those constraints plus continuous change DO NOT uniquely select a nonlinear K.')
    print('LIMIT: Minkowski, Lagrangian, chosen phi and lambda, and background time PREASSUMED.')
if __name__=='__main__':main()
