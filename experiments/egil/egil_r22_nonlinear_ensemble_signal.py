#!/usr/bin/env python3
"""Egil R22: explicit ensemble-equivalence obstruction for nonlinear phase law.

A chosen pure-state nonlinear Hamiltonian H(|psi>)=g*<sigma_z>*sigma_x.
Two ensembles with the same initial density operator I/2 evolve to different
observable mixtures if the nonlinear evolution acts on conditional pure
states. The standard remote steering interpretation would enable signalling.
This is a finite, illustrative Gisin-type argument, not an empirical
demonstration that nature uses this nonlinear law.
"""
import json
from math import sqrt

def deriv(s,g=1):
    x,y,z=s
    return (0., -2*g*z*z, 2*g*z*y)

def vec_add(v,w,scale):
    return tuple(a+scale*b for a,b in zip(v,w))

def rk4(s,h,g=1):
    k1=deriv(s,g)
    k2=deriv(vec_add(s,k1,h/2),g)
    k3=deriv(vec_add(s,k2,h/2),g)
    k4=deriv(vec_add(s,k3,h),g)
    return tuple(s[i]+(h/6)*(k1[i]+2*k2[i]+2*k3[i]+k4[i]) for i in range(3))

def evolve(s, time=.2, steps=10000, g=1):
    dt=time/steps
    for _ in range(steps):
        s=rk4(s,dt,g)
    assert abs(sum(z*z for z in s)-1)<1e-10
    return s

def mix(a,b):
    return tuple((x+y)/2 for x,y in zip(a,b))

def run():
    zplus=(0.,0.,1.)
    zminus=(0.,0.,-1.)
    xplus=(1.,0.,0.)
    xminus=(-1.,0.,0.)
    assert mix(zplus,zminus)==mix(xplus,xminus)==(0.,0.,0.)
    dz=mix(deriv(zplus),deriv(zminus))
    dx=mix(deriv(xplus),deriv(xminus))
    assert dz==(0.,-2.,0.) and dx==(0.,0.,0.)
    z_after=mix(evolve(zplus),evolve(zminus))
    x_after=mix(evolve(xplus),evolve(xminus))
    assert abs(z_after[1]-x_after[1])>.3
    assert all(abs(v)<1e-12 for v in x_after)
    # Different 'nonlinear' formulas can be physically null:
    # H(|psi>)=g*||psi||^2*I changes only global phase and hence no
    # density operator or measurable statistics for normalized psi.
    return {"status":"PASS", "same_initial_bloch_mixture":[0,0,0],
            "Z_ensemble_initial_derivative":dz,
            "X_ensemble_initial_derivative":dx,
            "Z_ensemble_bloch_at_t_0_2":z_after,
            "X_ensemble_bloch_at_t_0_2":x_after,
            "Z_prob_sigma_y_positive":(1+z_after[1])/2,
            "X_prob_sigma_y_positive":(1+x_after[1])/2,
            "assumptions":"given Hilbert qubit, projective preparation, ensemble steering, nonlinear evolution of pure conditional states, and no signalling between remote settings",
            "not_derived":"ontological impossibility of every nonlinear theory; a GTRCM micro-law; actual remote signalling in nature"}

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
