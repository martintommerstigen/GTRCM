#!/usr/bin/env python3
"""Kime R46: a physically standard QUANTUM counterpoint to R40 classical
second-order diffusion uniqueness.

For n>=3 qubits, |GHZ_±>=(|0...0>±|1...1>)/sqrt(2).
Under the same local Hamiltonian H=(omega/2) sum_i Z_i,
psi_±(t)=[exp(-i nωt/2)|0..0> ± exp(+i nωt/2)|1..1>]/sqrt(2).
Every proper reduced density operator of either family is EXACTLY
0.5(|0..0><0..0|+|1..1><1..1|), independently of +/- and t.
Yet the n-fold X observable has expectation ± cos(nωt).

This is standard GHZ/marginal mathematics (Walck & Lyons PRL 2008,
Linden & Wootters PRL 2002), NOT GTRCM-generated Hilbert ontology.
Different GLOBAL PREPARATIONS under SAME Hamiltonian, not two K laws.
Quantum n-way coherence is physical in the assumed Hilbert regime and
unavailable to all isolated proper-subsystem measurements.
"""
from itertools import product
from math import cos,sqrt
import numpy as np

def vector(n,sign,t,omega=.73):
    d=1<<n
    psi=np.zeros(d,complex)
    psi[0]=np.exp(-.5j*n*omega*t)/sqrt(2)
    psi[-1]=sign*np.exp(.5j*n*omega*t)/sqrt(2)
    return psi

def partial_density(psi,n,keep):
    tensor=psi.reshape((2,)*n)
    trace=tuple(i for i in range(n) if i not in keep)
    mat=np.transpose(tensor,keep+trace).reshape(2**len(keep),2**len(trace))
    return mat@mat.conj().T

def main():
    checks=0
    for n in range(3,8):
        for t in (0.,.17,.31):
            plus=vector(n,+1,t)
            minus=vector(n,-1,t)
            assert abs(np.vdot(plus,minus))<1e-13
            assert np.isclose(np.linalg.norm(plus),1)
            for mask in range(1,(1<<n)-1):
                keep=tuple(i for i in range(n) if mask&(1<<i))
                rp=partial_density(plus,n,keep)
                rm=partial_density(minus,n,keep)
                assert np.max(abs(rp-rm))<1e-13,(n,t,keep)
                expected=np.zeros_like(rp)
                expected[0,0]=expected[-1,-1]=.5
                assert np.max(abs(rp-expected))<1e-13
                checks+=1
            obsplus=np.vdot(plus,plus[::-1]).real
            obsminus=np.vdot(minus,minus[::-1]).real
            expected=cos(n*.73*t)
            assert abs(obsplus-expected)<1e-12
            assert abs(obsminus+expected)<1e-12
            print('n',n,'t',t,'all proper reductions identical,'
                  ' global X^n plus/minus',round(obsplus,9),round(obsminus,9))
    assert checks==sum(3*((1<<n)-2) for n in range(3,8))
    print('PASS',checks,'full reduced density-matrix comparisons of all proper nonempty subsystems')
    print('Same continuous unitary local Hamiltonian; different GHZ global initial phase.')
    print('NEG: quantum dynamics not compelled by classical second-order diffusion closure.')
    print('LIMIT: tensor product, Hilbert space, Born and qubit subsystem factorization assumed.')
if __name__=='__main__':main()
