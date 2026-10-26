#!/usr/bin/env python3
"""H8 observer-inside-equation exact / numerical conditional crosscheck.
All modes and canonical Hamiltonian are imported as a toy REP, not physical GEN.
pip install numpy scipy; python 2026-10-26_observer_internal_dynamics_h8.py
"""
from math import pi
import json
import numpy as np
from scipy.integrate import solve_ivp

g=1.5
omega_c=1.3

def solve(eps=0.0,gauge=False):
    K=np.array([[1+g,-g,eps],[-g,1+g,0],[eps,0,omega_c**2]])
    assert np.min(np.linalg.eigvalsh(K))>0
    y0=np.array([1.,0.,1.,0.,0.,0.])
    def rhs(t,y):
        q=y[:3]; p=y[3:]
        lapse=1+0.4*q[0]**2 if gauge else 1.
        return lapse*np.r_[p,-K@q]
    tt=np.linspace(0,8,4001)
    sol=solve_ivp(rhs,(0,8),y0,t_eval=tt,rtol=2e-12,atol=2e-13,method="DOP853")
    assert sol.success
    a=sol.y.T
    energy=.5*(np.sum(a[:,3:]**2,axis=1)+np.einsum("ni,ij,nj->n",a[:,:3],K,a[:,:3]))
    assert np.max(abs(energy-energy[0]))<2e-9
    qs,qm,qc,ps,pm,pc=a.T
    phi=np.unwrap(np.arctan2(-pc/omega_c,qc))
    R2=qc**2+(pc/omega_c)**2
    assert R2.min()>.5 and min(np.diff(phi))>0
    # Derivative with respect to the *unscaled* numerical parameter; lapse
    # multiplies this entire expression when gauge=True.
    dphi=omega_c+eps*qs*qc/(omega_c*R2)
    if not gauge:
        assert np.max(abs(np.gradient(phi,tt)[10:-10]-dphi[10:-10]))<.001
    return tt,phi,a,float(np.max(abs(energy-energy[0]))),dphi

t,phi,a,e0,d0=solve()
xs,ym=a[:,0],a[:,1]
ideal=.5*(np.cos(t)+np.cos(2*t))
meter=.5*(np.cos(t)-np.cos(2*t))
assert np.max(abs(xs-ideal))<1e-9
assert np.max(abs(ym-meter))<1e-9
assert np.max(abs(xs-np.cos(t)+ym))<1e-9
assert abs((.5*(np.cos(pi/2)+np.cos(pi)))-(-.5))<1e-12
assert abs(.5*(np.cos(2*pi)-np.cos(4*pi)))<1e-12

t0,phi0,y0,e1,rate=solve(.15,False)
t1,phi1,y1,e2,_=solve(.15,True)
grid=np.linspace(.05,min(phi0[-1],phi1[-1])-.05,600)
aligned=max(float(np.max(abs(np.interp(grid,phi0,y0[:,j])-np.interp(grid,phi1,y1[:,j])))) for j in range(6))
unaligned=float(np.max(abs(y0-y1)))
assert aligned<1e-5 and unaligned>.1
assert float(np.min(rate))>0
# Exact analytical theorem on H=E: {F,f*(H-E)}=f*{F,H} for f>0,
# so dF/dphi is unchanged along the same on-shell relational orbit.
result={
    "status":"REP DER DEM: a chosen effective observer-system-clock model, not GTRCM GEN",
    "normal_mode_frequencies":[1,2],
    "pointer_equals_negative_system_disturbance":True,
    "reversible_meter_record_at_t_2pi":0.0,
    "energy_residuals":[e0,e1,e2],
    "coupled_clock_rate_range":[float(np.min(rate)),float(np.max(rate))],
    "clock_free_rate":omega_c,
    "gauge_rescale":"f(z)=1+0.4*q_s^2",
    "max_difference_at_equal_internal_clock_phase":aligned,
    "max_difference_at_equal_arbitrary_coordinate":unaligned,
    "caution":"No positive-energy fundamental clock, no permanent memory or Born rule, no emergent metric or gravity derived."
}
print(json.dumps(result,indent=2))
