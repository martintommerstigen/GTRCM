#!/usr/bin/env python3
"""Kime R52: a finite Page-Wootters-style history state can be stationary
under joint shift and contain nontrivial INTERNAL conditional evolution.

Assumptions: Hilbert clock C^N, qubit, chosen N=4, U=diag(1,i),
U^4=I, conditional Born projections and tensor-product composition.
Psi=(1/sqrt(N)) sum_t |t>_C tensor U^t|+>_S.
Joint V = SHIFT_C tensor U_S fixes Psi exactly, though conditioned on
clock reading t the system state is U^t|+>, different for every t.
R is a static quantum history-state representation, NOT an assertion
that the actual cosmological universe is stationary, nor a GEN of time.
Standard background: Page & Wootters, PRD 27 2885 (1983).
"""
from math import sqrt
import numpy as np

def main():
    N=4
    U=np.diag((1,1j)).astype(complex)
    assert np.allclose(np.linalg.matrix_power(U,N),np.eye(2))
    shift=np.zeros((N,N),complex)
    for t in range(N):shift[(t+1)%N,t]=1
    V=np.kron(shift,U)
    initial=np.array([1,1],complex)/sqrt(2)
    psi=np.zeros((N,2),complex)
    for t in range(N):psi[t]=np.linalg.matrix_power(U,t)@initial/sqrt(N)
    state=psi.reshape(2*N)
    assert abs(np.vdot(state,state)-1)<1e-12
    assert np.max(abs(V@state-state))<1e-12

    reduced_clock=psi@psi.conj().T
    reduced_system=psi.T@psi.conj()
    assert np.allclose(reduced_system,np.eye(2)/2,atol=1e-12)
    purity_total=abs(np.vdot(state,state))**2
    purity_local=np.trace(reduced_system@reduced_system).real
    assert abs(purity_total-1)<1e-12 and abs(purity_local-.5)<1e-12
    Z=np.diag([1,-1])
    X=np.array([[0,1],[1,0]])
    Y=np.array([[0,-1j],[1j,0]])
    observations=[]
    for t in range(N):
        p=float(np.vdot(psi[t],psi[t]).real)
        assert abs(p-1/N)<1e-12
        conditional=psi[t]/sqrt(p)
        assert np.max(abs(conditional-np.linalg.matrix_power(U,t)@initial))<1e-12
        obs=(float(np.vdot(conditional,X@conditional).real),
             float(np.vdot(conditional,Y@conditional).real))
        observations.append(obs)
        print('clock record',t,'p=',round(p,10),
              'conditional <X>,<Y>:',tuple(round(x,10) for x in obs))
    for t in range(1,N):
        assert np.linalg.norm(np.array(observations[t])-observations[t-1])>1
    print('joint V stationarity exact, global purity',purity_total,
          'local system purity',purity_local)
    print('PASS: invariant joint state, distinguishable clock-conditioned phase records.')
    print('LIMIT: clock Hilbert space, Born, tensor product, chosen U and N'
          ' imported. No continuous fundamental time generated.')
if __name__=='__main__':main()
