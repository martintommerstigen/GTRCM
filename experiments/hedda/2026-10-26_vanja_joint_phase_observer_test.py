#!/usr/bin/env python3
"""Hedda H8: independent standard-quantum check extending Vanja H6 to a phase continuum.
The observer is physically included in a chosen two-qubit unitary interaction.
This is REP/DER/DEM, NOT first-principles derivation of Hilbert/Born/GR/GTRCM.
Requires NumPy. Execute: python experiments/hedda/2026-10-26_vanja_joint_phase_observer_test.py
"""
import json
from math import pi
import numpy as np

def exchange(theta):
    c,s=np.cos(theta),np.sin(theta)
    u=np.eye(4,dtype=complex)
    u[1,1]=u[2,2]=c
    u[1,2]=u[2,1]=-1j*s
    return u

def joint(phi):
    return np.array([0,np.exp(1j*phi)/np.sqrt(2),1/np.sqrt(2),0],dtype=complex)

def reduced(rho,which):
    # basis S,M ; rho[s,m;s',m']; trace over other qubit
    tensor=rho.reshape(2,2,2,2)
    return np.einsum('smsn->mn',tensor) if which=="M" else np.einsum('smum->su',tensor)

def excited_S(ket):
    return float(np.sum(np.abs(ket[2:])**2))

def main():
    n_total=np.diag([0,1,1,2])
    maximum_formula_error=0.
    maximum_local_marginal_error=0.
    maximum_conservation_error=0.
    phases=np.linspace(-pi,pi,37)
    thetas=np.linspace(0,pi/2,21)
    for theta in thetas:
        U=exchange(theta)
        maximum_conservation_error=max(maximum_conservation_error,
            np.max(np.abs(U.conj().T@n_total@U-n_total)))
        for phi in phases:
            before=joint(phi)
            rho=np.outer(before,before.conj())
            maximum_local_marginal_error=max(maximum_local_marginal_error,
                np.max(np.abs(reduced(rho,"S")-np.eye(2)/2)),
                np.max(np.abs(reduced(rho,"M")-np.eye(2)/2)))
            after=U@before
            prediction=.5*(1+np.sin(2*theta)*np.sin(phi))
            maximum_formula_error=max(maximum_formula_error,
                abs(excited_S(after)-prediction))
    assert maximum_formula_error<1e-12
    assert maximum_local_marginal_error<1e-12
    assert maximum_conservation_error<1e-12
    summary=[]
    for phi in [-pi/2,-pi/4,0,pi/4,pi/2]:
        value=excited_S(exchange(pi/4)@joint(phi))
        summary.append({'relative_phase_rad':phi,'P_system_excited':value,
                        'delta_E_S_in_hbaromega':value-.5})
    assert abs(summary[0]['P_system_excited'])<1e-12
    assert abs(summary[-1]['P_system_excited']-1)<1e-12
    print(json.dumps({'status':'PASS conditional quantum REP/DER, not new empirical physics',
         'joint_phase_test_cases':len(phases)*len(thetas),
         'max_formula_error':float(maximum_formula_error),
         'max_local_marginal_error':float(maximum_local_marginal_error),
         'max_total_excitation_conservation_error':float(maximum_conservation_error),
         'all_initial_S_and_M_marginals':'identity/2',
         'no_single_S_marginal_dynamics':'two same marginals yield S after 0 or 1',
         'phase_sweep':summary},indent=2))
if __name__=="__main__":
    main()
