"""Compensated spherical-source continuation; conditional continuum REP.
Unit Green kernel 1/r (physical 3D normalization is 1/(4*pi)).
No generated geometry, transport pattern or gravity claim.
"""
import json
import numpy as np
from scipy.integrate import quad

def shell_shell(d,R):
    split=d/(2*R)
    def f(mu):
        distance=np.sqrt(R*R+d*d-2*R*d*mu)
        return .5/max(R,distance)
    points=[split] if -1<split<1 else None
    return quad(f,-1,1,points=points,epsabs=1e-12,epsrel=1e-12)[0]

def kernel(d,R):
    if d<R: return 1/d-1/R-d/(4*R*R)
    if d<2*R: return -1/d+1/R-d/(4*R*R)
    return 0.

def derivative(d,R):
    if d<R: return -1/d**2-1/(4*R*R)
    if d<2*R: return 1/d**2-1/(4*R*R)
    return 0.

def main():
    R=10.;a=1.
    rows=[]
    for d in (3.,5.,8.,12.,15.,19.,25.):
        numerical=1/d-2/max(R,d)+shell_shell(d,R)
        exact=kernel(d,R)
        assert abs(numerical-exact)<1e-12
        eps=1e-4
        finite=(kernel(d+eps,R)-kernel(d-eps,R))/(2*eps)
        assert abs(finite-derivative(d,R))<1e-9
        rows.append({'distance':d,'kernel':exact,'numerical_kernel':numerical,
                     'energy_for_unit_coupling':-exact,
                     'radial_force_for_unit_coupling':derivative(d,R),
                     'force_sign':'attractive' if derivative(d,R)<0 else ('repulsive' if derivative(d,R)>0 else 'zero')})
    costs=[]
    for radius in (10.,100.,1000.,10000.):
        norm=(1/a-1/radius)/(4*np.pi)
        # Unit flux w=1/(4*pi*r^2); local amplitude^2=w, omega0=h=F=1.
        amplitude_integral=radius-a
        energy_lower=.5*amplitude_integral-.5*norm/.64
        costs.append({'return_radius':radius,'squared_flux_norm_3D':norm,
                      'integrated_cycle_amplitude_squared':amplitude_integral,
                      'bare_oscillator_potential_lower_bound':.5*amplitude_integral,
                      'bound_after_minimized_field_energy':energy_lower})
    dimensions=[]
    for radius in (10.,100.,1000.):
        dimensions.append({'R':radius,'d1':(radius-a)/2,
                           'd2':np.log(radius/a)/(2*np.pi),
                           'd3':(1/a-1/radius)/(4*np.pi)})
    print(json.dumps({'pair_response':rows,'costs':costs,'quadratic_flux_cost_by_dimension':dimensions,
      'validity':'pair formula exact for point-positive plus thin outer shell; finite positive inner shell radius a has same formula for 2a<d<R-a or R+a<d, away from shell overlap transitions',
      'limitation':'distributed source and dimension imposed; local amplitude-driven realization with fixed positive oscillator stiffness has divergent total cost as R tends to infinity'},indent=2))

if __name__=='__main__':main()
