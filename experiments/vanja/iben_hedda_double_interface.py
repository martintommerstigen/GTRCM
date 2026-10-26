#!/usr/bin/env python3
"""Vanja Rolf 2026-10-26: extend Iben's K-interface with a finite slab,
and combine with Hedda's massless-flow invariant mass.
REP/DER/DEM/NEG in 1+1 Minkowski. No horizon or multiverse generated.
Run: python experiments/vanja/iben_hedda_double_interface.py
Requires NumPy and SciPy.
"""
import json, cmath, math
import numpy as np
from scipy.integrate import solve_ivp

L=1.
alpha=4.

def analytic(k,L=L,alpha=alpha):
    theta=k*L
    C=math.cos(theta)
    S=math.sin(theta)
    A=(alpha+1/alpha)/2
    t=cmath.exp(-1j*theta)/(C-1j*A*S)
    r=-(alpha-1/alpha)*S/(2j*C+(alpha+1/alpha)*S)
    return r,t

def numeric(k,L=L,alpha=alpha):
    def rhs(x,z):return [z[1]/alpha,-alpha*k*k*z[0]]
    def prop(z0):
        sol=solve_ivp(rhs,(0,L),z0,rtol=2e-12,
                      atol=2e-13,max_step=.002)
        assert sol.success
        return sol.y[:,-1]
    v0=prop([1+0j,1j*k])
    v1=prop([1+0j,-1j*k])
    r=-(v0[1]-1j*k*v0[0])/(v1[1]-1j*k*v1[0])
    t=(v0[0]+r*v1[0])*cmath.exp(-1j*k*L)
    return r,t

def phase_derivative(k,L=L,alpha=alpha,dk=1e-5):
    tm=analytic(k-dk,L,alpha)[1]
    tp=analytic(k+dk,L,alpha)[1]
    return cmath.phase(tp/tm)/(2*dk)

def main():
    rows=[]
    for theta in [math.pi/4,math.pi/2,math.pi,3*math.pi/2,2*math.pi]:
        k=theta/L
        r,t=analytic(k)
        rn,tn=numeric(k)
        R,T=abs(r)**2,abs(t)**2
        assert abs(R+T-1)<1e-12
        assert abs(r-rn)<1e-9 and abs(t-tn)<1e-9
        # Classical narrow-band massless outgoing energy streams.
        M_over_E=2*math.sqrt(R*T)
        momentum_over_E=T-R
        assert abs(M_over_E**2+momentum_over_E**2-1)<1e-12
        rows.append(dict(kL=theta,R=R,T=T,
                         transmission_phase=cmath.phase(t),
                         relative_delay_times_group_velocity_over_L=phase_derivative(k)/L,
                         outgoing_null_stream_mass_energy_ratio=M_over_E,
                         outgoing_momentum_over_E=momentum_over_E))
    r,t=analytic(math.pi)
    assert abs(r)<1e-14 and abs(t-1)<1e-14
    expected=(alpha+1/alpha)/2-1
    assert abs(phase_derivative(math.pi)-expected)<1e-8
    r,t=analytic(math.pi/2)
    assert abs(abs(r)**2-225/289)<1e-12
    assert abs(abs(t)**2-64/289)<1e-12
    for k in [.36,1.,math.pi/2,math.pi]:
        ri,ti=analytic(k,alpha=1/alpha)
        r,t=analytic(k)
        assert abs(ri+r)<1e-12 and abs(ti-t)<1e-12
    print(json.dumps(dict(status="PASS",alpha=alpha,
        notes=["Iben: the isolated bulk dispersion is identical.",
               "Hedda: two massless outgoing classical streams may have nonzero total invariant mass.",
               "At kL=n*pi r=0 and t=1, yet relative d arg t/dk=L*((alpha+1/alpha)/2-1).",
               "K>0 preserves local null slopes; reflection is not a causal/event horizon.",
               "A physical smooth double-kink wall and backreaction have NOT been derived.",
               "A narrow-band packet is not a perfectly monochromatic mode; finite reflection remains.",
               "Assumes flat 1+1 spacetime, external/static wall, and field coupling; not GTRCM GEN."],
        results=rows),indent=2))
if __name__=="__main__":main()
