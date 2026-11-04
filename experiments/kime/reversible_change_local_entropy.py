#!/usr/bin/env python3
"""Kime R53: a globally reversible and pure interaction can create local
mixing/recorded alternatives without universal thermodynamic time arrow.

Quantum CNOT on source S and record E:
  |+>|0> --CNOT--> (|00>+|11>)/sqrt(2).
Global unitary inverse is CNOT (self inverse); local S purity 1 -> 1/2
and von Neumann entropy 0 -> 1 bit. Reversing CNOT restores local purity.
No permanent record if erased and environment returned.
This is textbook entanglement-decoherence, not GTRCM-generated Born/GR,
nor proof of irreversible physical measurement from no global state.
"""
import numpy as np
from math import sqrt,log2

def reduced_A(rho):
    return np.einsum("abcb->ac",rho.reshape(2,2,2,2))

def S(rho):
    vals=np.linalg.eigvalsh(rho)
    return float(-sum(float(v)*log2(float(v)) for v in vals if v>1e-13))

def main():
    plus=np.array([1,1],complex)/sqrt(2)
    zero=np.array([1,0],complex)
    initial=np.kron(plus,zero)
    U=np.array([[1,0,0,0],[0,1,0,0],[0,0,0,1],[0,0,1,0]],complex)
    assert np.max(abs(U@U-np.eye(4)))<1e-12
    evolved=U@initial
    after=np.outer(evolved,evolved.conj())
    before=np.outer(initial,initial.conj())
    assert abs(S(before))<1e-12
    local_before=reduced_A(before)
    local_after=reduced_A(after)
    assert np.allclose(local_before,np.outer(plus,plus.conj()))
    assert np.allclose(local_after,np.eye(2)/2)
    assert abs(S(local_before))<1e-12
    assert abs(S(local_after)-1)<1e-12
    assert abs(S(after))<1e-12
    recovered=U@evolved
    assert np.allclose(recovered,initial)
    print('global entropy before/after/reversed:',S(before),S(after),S(before))
    print('local source entropy before/after/reversed:',S(local_before),S(local_after),S(local_before))
    print('record source perfect Z-correlation after CNOT')
    p=np.abs(evolved)**2
    assert np.allclose(p,[.5,0,0,.5])
    print('PASS: local record and apparent entropy from global reversible interaction;'
          ' erasure available by controlled inverse.')
    print('NEG: local entropy increase alone is NOT proof of fundamental irreversible time arrow.')
    print('LIMIT: Hilbert, tensor products, Born, special initial state, external gates ASSUMED.')
if __name__=='__main__':main()
