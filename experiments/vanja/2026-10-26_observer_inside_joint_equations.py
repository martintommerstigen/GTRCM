#!/usr/bin/env python3
"""Vanja Rolf, 2026-10-26: observer-inclusive relative quantum dynamics.
Uses an assumed Hilbert space, Born rule, unitary excitation exchange and a
finite clock. NOT a first-principles GTRCM quantum/clock derivation.
Requires numpy. Run: python experiments/vanja/2026-10-26_observer_inside_joint_equations.py
"""
import json
import math
import numpy as np

N=8
THETA=math.pi/4

def exchange(theta):
    # Ordered quantum basis: |00>,|01>,|10>,|11>, first bit=system.
    u=np.eye(4,dtype=complex)
    c=math.cos(theta)
    s=math.sin(theta)
    u[1,1]=u[2,2]=c
    u[1,2]=u[2,1]=-1j*s
    return u

def binary_entropy(p):
    return (-p*math.log2(p)-(1-p)*math.log2(1-p)) if 0<p<1 else 0.

def measurement_probe(theta):
    p=math.sin(theta)**2
    return dict(angle=theta,
                click_given_initial_ground=0.,
                click_given_initial_excited=p,
                mutual_info_equal_binary_prior_bits=binary_entropy(p/2)-binary_entropy(p)/2,
                expected_meter_energy_hbaromega=p/2,
                expected_system_energy_change_hbaromega=-p/2)

def main():
    u=exchange(THETA)
    identity=np.eye(4)
    Ntot=np.diag([0.,1.,1.,2.])
    assert np.max(abs(u.conj().T@u-identity))<1e-12
    assert np.max(abs(u.conj().T@Ntot@u-Ntot))<1e-12
    psi0=np.array([0,0,1,0],dtype=complex) # |system=1,meter=0>
    sequence=[]
    for n in range(N+1):
        psi=np.linalg.matrix_power(u,n)@psi0
        ps=float(abs(psi[2])**2+abs(psi[3])**2)
        pm=float(abs(psi[1])**2+abs(psi[3])**2)
        assert abs(ps+pm-1)<1e-12
        assert abs(ps-math.cos(n*THETA)**2)<1e-12
        sequence.append(dict(clock=n,system_with_reused_coherent_meter=ps,
               system_with_fresh_unexcited_meter_each_step=math.cos(THETA)**(2*n),
               meter_excitation=pm))
    assert abs(sequence[4]['system_with_reused_coherent_meter']-1)<1e-12
    assert abs(sequence[4]['system_with_fresh_unexcited_meter_each_step']-1/16)<1e-12
    # Global stationary joint history state: clock labels physically assumed.
    history=np.concatenate([np.linalg.matrix_power(u,n)@psi0 for n in range(N)])/math.sqrt(N)
    clock_shift=np.roll(np.eye(N),1,axis=0)
    joint_step=np.kron(clock_shift,u)
    assert np.linalg.norm(joint_step@history-history)<1e-12
    assert abs(np.vdot(history,history)-1)<1e-12
    for n in range(N):
        conditional=math.sqrt(N)*history[4*n:4*n+4]
        assert np.linalg.norm(conditional-np.linalg.matrix_power(u,n)@psi0)<1e-12
    # Same S and M marginals; distinct SYSTEM-METER RELATIONAL PHASES.
    psi_plus=np.array([0,1j/math.sqrt(2),1/math.sqrt(2),0],dtype=complex)
    psi_minus=np.array([0,-1j/math.sqrt(2),1/math.sqrt(2),0],dtype=complex)
    def marginals(psi):
        rho=np.outer(psi,psi.conj()).reshape(2,2,2,2)
        return np.einsum('imjm->ij',rho),np.einsum('imin->mn',rho)
    splus,mplus=marginals(psi_plus)
    sminus,mminus=marginals(psi_minus)
    assert np.allclose(splus,np.eye(2)/2) and np.allclose(mplus,np.eye(2)/2)
    assert np.allclose(splus,sminus) and np.allclose(mplus,mminus)
    evolved_plus=u@psi_plus
    evolved_minus=u@psi_minus
    assert abs(abs(evolved_plus[2])**2-1)<1e-12
    assert abs(abs(evolved_minus[1])**2-1)<1e-12
    samples=[measurement_probe(t) for t in
             (0,math.pi/12,math.pi/6,math.pi/4,math.pi/3,math.pi/2)]
    assert abs(samples[3]['mutual_info_equal_binary_prior_bits']-.31127812445913283)<1e-12
    assert abs(samples[3]['expected_meter_energy_hbaromega']-.25)<1e-12
    assert abs(samples[-1]['mutual_info_equal_binary_prior_bits']-1)<1e-12
    # Coarse-grained records omit nonnegative conditional path relative entropy.
    pf=np.array([.35,.15,.05,.45])
    pr=np.array([.25,.25,.25,.25])
    qf=np.array([pf[0]+pf[2],pf[1]+pf[3]])
    qr=np.array([pr[0]+pr[2],pr[1]+pr[3]])
    kl_full=float(np.sum(pf*np.log(pf/pr)))
    kl_records=float(np.sum(qf*np.log(qf/qr)))
    assert 0<kl_records<kl_full
    assert abs(kl_full-.22517354283677446)<1e-12
    assert abs(kl_records-.02013551355068882)<1e-12
    print(json.dumps(dict(status="PASS",clock_states=N,
         global_joint_stationarity_norm=float(np.linalg.norm(joint_step@history-history)),
         qubit_conserved_quantity="N_S+N_M, equals system+pointer excitation energy in units hbar*omega",
         measurement_samples=samples,coherent_reuse_vs_fresh_meter=sequence,
         path_projection_KL={'full_joint_D':kl_full,'meter_only_D':kl_records,
                'hidden_conditional_D':kl_full-kl_records},
         same_marginals_opposite_responses={'reduced_S':splus.real.tolist(),
              'reduced_M':mplus.real.tolist(),
              'next_S_excitation_plus':float(abs(evolved_plus[2])**2),
              'next_S_excitation_minus':float(abs(evolved_minus[2])**2)},
         assumptions=[
             "Hilbert space, Born rule, chosen qubits, observer partition, interaction, quantum clock, conditional readout are imported REP.",
             "Reused coherent meter is not classical memory; recording would require additional physically modeled degrees.",
             "Fresh meter means a DIFFERENT apparatus intervention, not simply a different perspective on identical events.",
             "No unique natural coupling or Einstein/Born/particle/QCD law follows from observer inclusion."],
         conclusion="joint observer-system dynamics with finite internal clock, conserved excitation and measurable physical history dependence"),indent=2))
if __name__=="__main__": main()
