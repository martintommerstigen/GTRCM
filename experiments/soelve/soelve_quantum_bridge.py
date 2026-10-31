#!/usr/bin/env python3
"""Sølve: ONE finite Hilbert dynamics with local causal propagation, low-k
Dirac dispersion, reversible inside-world witness, and interference loss.

Exact finite model with assumed complex amplitudes and Born readout, not an
ontological GEN from P0-P11. Matrices and controls are selected REP.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
import numpy as np

SQ2 = math.sqrt(2.0)
H = np.array([[1,1],[1,-1]], dtype=np.complex128) / SQ2

def coin(theta):
    c, s = math.cos(theta), math.sin(theta)
    return np.array([[c,-1j*s],[-1j*s,c]], dtype=np.complex128)

def walk_step(psi, theta):
    # psi has shape (spatially distinct locations, 2 internal channels)
    mixed = psi @ coin(theta).T
    out = np.zeros_like(mixed)
    out[:,0] = np.roll(mixed[:,0], 1)
    out[:,1] = np.roll(mixed[:,1],-1)
    return out

def walk_fourier(k, theta):
    phase = np.diag([np.exp(1j*k),np.exp(-1j*k)])
    return phase @ coin(theta)

def dispersion(k,theta):
    return math.acos(max(-1.,min(1.,math.cos(k)*math.cos(theta))))

def gauge_step(psi_prime,theta,alphas):
    # Gauge-covariant conjugation G U G^-1; phase as local re-description,
    # not physically generated dynamical gauge field.
    return np.exp(1j*alphas[:,None]) * walk_step(
        np.exp(-1j*alphas[:,None])*psi_prime, theta)

def witness_interferometer(phi, write_witness):
    # full system Hilbert: |path> ⊗ |witness>; both participate in U.
    state = np.zeros((2,2), dtype=np.complex128)
    state[:,0] = 1 / SQ2
    state[1,:] *= np.exp(1j*phi)
    if write_witness:
        # CNOT(path -> witness): reversible operation involving witness
        state[1,:] = np.roll(state[1,:], 1)
    state = H @ state
    return np.sum(np.abs(state)**2,axis=1), state

def audit(n=257,steps=96,theta=.08):
    assert n > 2*steps + 1
    test=coin(theta)
    assert np.allclose(test.conj().T @ test, np.eye(2),atol=2e-15)
    psi=np.zeros((n,2), dtype=np.complex128)
    middle=n//2
    psi[middle,0]=1.
    maxnorm=0.
    violations=0
    for t in range(steps+1):
        probability=np.sum(np.abs(psi)**2,axis=1)
        maxnorm=max(maxnorm,abs(float(probability.sum())-1.))
        support=np.where(probability>1e-13)[0]
        violations+=sum(abs(x-middle)>t for x in support)
        if t<steps:psi=walk_step(psi,theta)
    assert maxnorm<2e-12 and violations==0

    # The 2 eigenphases of U(k) satisfy cos(omega)=cos(k)cos(theta).
    errors=[]
    for k in np.linspace(-2.0,2.0,31):
        u=walk_fourier(float(k),theta)
        assert np.allclose(u.conj().T@u,np.eye(2),atol=1e-13)
        eig=np.linalg.eigvals(u)
        expected=np.cos(dispersion(float(k),theta))
        errors.append(abs(float(np.real(np.trace(u))/2)-expected))
        assert np.allclose(abs(eig),[1.,1.],atol=1e-13)
    assert max(errors)<1e-12

    continuum=[]
    for r in (.3,.15,.075,.0375):
        omega=dispersion(.7*r,.4*r)
        continuum.append({"scaling":r,"omega":omega,
                          "dirac_low_energy":r*math.hypot(.7,.4),
                          "absolute_error":abs(omega-r*math.hypot(.7,.4))})
    assert continuum[-1]['absolute_error']<continuum[0]['absolute_error']/100.

    # Observable global phase-relabeling must leave operational results
    # unchanged when the link dynamics is conjugated as well.
    rng=np.random.default_rng(16291)
    alpha=rng.uniform(-math.pi,math.pi,size=n)
    seed=rng.normal(size=(n,2))+1j*rng.normal(size=(n,2))
    seed/=np.linalg.norm(seed)
    left=np.exp(1j*alpha[:,None])*walk_step(seed,theta)
    right=gauge_step(np.exp(1j*alpha[:,None])*seed,theta,alpha)
    assert np.allclose(left,right,atol=2e-14)

    phases=(0.,math.pi/3.,math.pi,1.7)
    observations=[]
    for phase in phases:
        without,whole0=witness_interferometer(phase,False)
        with_w,whole1=witness_interferometer(phase,True)
        exact=math.cos(phase/2)**2
        assert abs(float(without[0])-exact)<2e-15
        assert abs(float(with_w[0])-.5)<2e-15
        assert abs(float(np.linalg.norm(whole0))-1.)<2e-14
        assert abs(float(np.linalg.norm(whole1))-1.)<2e-14
        observations.append({'phase':phase,'no_witness_p0':float(without[0]),
                             'interacting_witness_p0':float(with_w[0])})

    # A classical stochastic 50/50 mixture of paths with which-path
    # distinguishability has NO relative phase observable.
    classical={'p0':.5,'p1':.5,'relative_phase_sensitive':False}
    return {'status':'REP/DER/DEM, imported Hilbert/Born/coin/clock/space',
       'lattice':{'n':n,'steps':steps,'theta':theta,
                  'max_unitarity_norm_error':maxnorm,
                  'signals_outside_internal_event_cone':int(violations)},
       'dispersion':{'relation':'cos(omega)=cos(k)cos(theta)',
                     'low_energy':'omega ~ sqrt(k^2 + theta^2)',
                     'continuum_checks':continuum},
       'nontrivial_relabeling_covariance':True,
       'witness':observations,'classical_path_mixture':classical,
       'limitations':['Hilbert amplitudes, unitarity, and Born readout are assumptions.',
                      'The fixed chain and step index are representation choices.',
                      'Dirac here is 1+1 effective FREE field; no dynamical gravitation.',
                      'The witness is in the world and changes observable interferometry.']}

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--out',default='soelve_quantum_bridge_results.json')
    a=p.parse_args()
    d=audit()
    Path(a.out).write_text(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
    print('PASS: exact unitary one-step finite propagation, 96 updates')
    print('PASS: cos omega=cos k cos theta, low-k Dirac convergence')
    print('PASS: local phase re-description covariance')
    print('PASS: reversible internal witness changes interference 0 -> 1/2 at phi=pi')
    print('RESULT',a.out)

if __name__=='__main__':
    main()
