#!/usr/bin/env python3
"""Kime R50. A locally admissible positive map need not be physically
admissible under composition with ALL physically possible other delheter.

Chosen STANDARD QM: transposition T:rho->rho^T of one qubit is positive,
trace preserving, affine, invertible with positive inverse (itself).
But (T⊗I)(|Bell><Bell|) has eigenvalues -1/2,+1/2,+1/2,+1/2;
hence T is not completely positive and cannot be a standalone local
quantum channel applicable to an arbitrary entangled companion.

This is the standard Peres/Choi positive-vs-completely-positive NEG,
not a new result and does not generate tensor-product quantum physics.
"""
import numpy as np
from math import sqrt,isclose

def partial_transpose_first(rho):
    return rho.reshape(2,2,2,2).transpose(2,1,0,3).reshape(4,4)

def main():
    Z=np.array([[1,0],[0,-1]],complex)
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]],complex)
    I=np.eye(2,dtype=complex)
    checks=0
    for theta in np.linspace(0,np.pi,17):
        for phase in np.linspace(0,2*np.pi,19):
            v=np.array([np.cos(theta/2),np.exp(1j*phase)*np.sin(theta/2)])
            rho=np.outer(v,v.conj())
            assert np.allclose(np.linalg.eigvalsh(rho.T),[0,1],atol=1e-12)
            assert np.trace(rho.T).real==1 or isclose(np.trace(rho.T).real,1)
            assert np.allclose(rho.T.T,rho)
            checks+=1
    bell=np.zeros(4,complex);bell[0]=bell[3]=1/sqrt(2)
    rho=np.outer(bell,bell.conj())
    localA=np.trace(rho.reshape(2,2,2,2),axis1=1,axis2=3)
    assert np.allclose(localA,I/2)
    block=partial_transpose_first(rho)
    e=np.linalg.eigvalsh(block)
    assert np.allclose(e,[-.5,.5,.5,.5],atol=1e-13),e
    assert np.isclose(np.trace(block).real,1)
    print('local qubit T positive on',checks,'pure preparations; T inverse=T positive')
    print('entangled Bell rho local reduced state',localA.tolist())
    print('partial transposition on 1st delhet: spectrum',e.tolist())
    print('PASS: global state after local transpose NOT positive; unphysical local quantum channel')
    print('KEY: physical composability forbids maps that look lawful in isolated subsystem.')
    print('LIMIT: assumed quantum Hilbert, tensor factor and physical positivity of joint states.')
if __name__=='__main__':main()
