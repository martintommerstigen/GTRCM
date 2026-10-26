#!/usr/bin/env python3
"""Vanja, 2026-10-26: two effective vacuum-regime spectra under ONE chosen field action.
Only Python stdlib. Model is NOT GTRCM GEN; bubble nucleation and gravity are omitted.
"""
import json
from math import sqrt,pi

epsilon=.1
g=.4

def U(phi,chi=0):
    return .25*(phi*phi-1)**2+epsilon*(phi**3/3-phi+2/3)+.5*(1+g*phi)*chi*chi+.25*chi**4

def grad(phi,chi):
    return ((phi*phi-1)*(phi+epsilon)+g*chi*chi/2,
            (1+g*phi)*chi+chi**3)

def hessian(phi,chi):
    return (3*phi*phi-1+2*epsilon*phi, 1+g*phi+3*chi*chi, g*chi)

def fd2(phi,chi,field,h=1e-4):
    if field=='phi':return (U(phi+h,chi)-2*U(phi,chi)+U(phi-h,chi))/h**2
    return (U(phi,chi+h)-2*U(phi,chi)+U(phi,chi-h))/h**2

def main():
    rows={}
    for name,phi in [('false',-1),('true',1)]:
        assert max(map(abs,grad(phi,0)))<1e-14
        mphi2,mchi2,cross=hessian(phi,0)
        assert mphi2>0 and mchi2>0 and cross==0
        assert abs(fd2(phi,0,'phi')-mphi2)<1e-6
        assert abs(fd2(phi,0,'chi')-mchi2)<1e-7
        rows[name]={'phi':phi,'vacuum_energy':U(phi),'mphi2':mphi2,'mchi2':mchi2,
                    'mphi':sqrt(mphi2),'mchi':sqrt(mchi2),
                    'omega_chi_at_k05':sqrt(.25+mchi2)}
    drho=rows['false']['vacuum_energy']-rows['true']['vacuum_energy']
    assert abs(drho-4*epsilon/3)<1e-13
    barrier_phi=-epsilon
    assert U(barrier_phi)>U(-1)>U(1)
    sigma=2*sqrt(2)/3 # epsilon=0 degenerate potential wall tension
    Rc=2*sigma/drho
    def E(R):return 4*pi*R*R*sigma-(4*pi/3)*R**3*drho
    def derivative(R):return 8*pi*R*sigma-4*pi*R*R*drho
    assert abs(derivative(Rc))<1e-10
    assert derivative(Rc*.8)>0>derivative(Rc*1.2)
    print(json.dumps({
      'result':'PASS: two minima, locally positive Hessian, different effective masses/dispersion',
      'parameters':{'epsilon':epsilon,'g':g},
      'models':rows,'energy_difference':drho,'barrier_phi':barrier_phi,
      'barrier_energy':U(barrier_phi),'wall_tension_epsilon_zero':sigma,
      'critical_radius_thin_wall_estimate':Rc,'critical_bubble_energy_approx':E(Rc),
      'limits':['The background 3+1 Minkowski geometry, two fields, action, time and constants are assumed.',
                'These are phase domains, NOT independently demonstrated universes.',
                'Thin-wall Rc uses symmetric potential tension; gravity and nucleation not calculated.',
                'Different EFFECTIVE masses do not imply different FUNDAMENTAL laws.']
    },indent=2))
if __name__=='__main__':main()
