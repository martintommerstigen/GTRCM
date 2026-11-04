#!/usr/bin/env python3
"""Kime R73: same quantum YES/NO effect does NOT imply same full
physical measurement+reaction instrument.

Assumed ordinary qubit Hilbert/Born/Kraus. Two trace-preserving
instruments implement the SAME POVM {P0,P1}:
A: K_yes=P0, K_no=P1 (Luders).
B: K_yes=|1><0|, K_no=|0><1| (outcome followed by flip).
Both have K_yes^dagger K_yes=P0 and K_no^dagger K_no=P1,
thus give identical current-outcome probabilities for EVERY prep.
But conditional next-state after yes is |0> for A and |1> for B.
A second Z probe yields P(0|yes,A)=1, P(0|yes,B)=0.
This demonstrates why GTRCM P6 'observation and reaction one physical
contact' forbids identifying a physical probe by its present POVM alone.
R67's q=2 selection was conditional on effect noncontextuality and does
not select future instrument dynamics.
"""
import numpy as np
from math import sin,cos,pi,isclose
from itertools import product

ket0=np.array([1,0],complex)
ket1=np.array([0,1],complex)
P0=np.outer(ket0,ket0.conj())
P1=np.outer(ket1,ket1.conj())
yes_A=P0
no_A=P1
yes_B=np.outer(ket1,ket0.conj())
no_B=np.outer(ket0,ket1.conj())

def branch(rho,K):
    sub=K@rho@K.conj().T
    p=float(np.trace(sub).real)
    return p,sub/p if p>1e-13 else None

def main():
    for ys,no in ((yes_A,no_A),(yes_B,no_B)):
        assert np.allclose(ys.conj().T@ys,P0)
        assert np.allclose(no.conj().T@no,P1)
        assert np.allclose(ys.conj().T@ys+no.conj().T@no,np.eye(2))
    checks=0
    for theta,phase in product(np.linspace(.1,2.9,14),
                               np.linspace(0,2*pi,19)):
        psi=np.array([cos(theta/2),np.exp(1j*phase)*sin(theta/2)])
        rho=np.outer(psi,psi.conj())
        pa,ra=branch(rho,yes_A)
        pb,rb=branch(rho,yes_B)
        assert isclose(pa,pb,rel_tol=1e-12)
        assert isclose(pa,np.trace(P0@rho).real,rel_tol=1e-12)
        assert np.allclose(ra,P0,atol=1e-12)
        assert np.allclose(rb,P1,atol=1e-12)
        assert isclose(np.trace(P0@ra).real,1,abs_tol=1e-12)
        assert isclose(np.trace(P0@rb).real,0,abs_tol=1e-12)
        checks+=1
    print('PASS',checks,'distinct current preparations, identical present YES probabilities')
    print('Both complete quantum instruments trace preserving, same effect POVM {P0,P1}.')
    print('Given YES, instrument A next P(0)=1 and B next P(0)=0.')
    print('NEG: same current effect is not the same physical reaction/continued-process law.')
    print('LIMIT: quantum Born and Kraus operators assumed, not GTRCM GEN.')
if __name__=='__main__':main()
