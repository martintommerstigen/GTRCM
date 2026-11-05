#!/usr/bin/env python3
"""Kime R108: same relational dynamics, different observer-conditioned
individuations. A mathematically precise counterexample to treating
an observer's 'things' as pre-given intrinsic states of all nature.

Representational toy, NOT fundamental particles:
4 ring labels with CTMC clockwise hazard a=3 and anticlockwise b=1.
Physical instrument O_parity distinguishes {0,2} and {1,3}.
Physical instrument O_halves distinguishes {0,1} and {2,3}.
Neither is an external all-seeing observer; each reports one bit.
For parity, generator strongly lumps: each local state exits its parity
block with rate a+b=4, so a 2-state autonomous CTMC exists.
For halves, exit rate out of block {0,1} is 1 from local 0,
3 from local 1. NO state-independent 2-state CTMC generator
for that observable for ALL preparations (failure of strong lumpability).
Given identical initial observation O_halves=0 but different hidden
world prep x0=0 or1, P(O_halves=1 at tiny t)=t or3t+O(t²).
Even with a perfectly noiseless readout, an observer-restricted
state label does not contain enough to determine its own future.

A third physically possible probe O_full that discriminates all
4 states does have a valid 4-state Markov generator and resolves
both. This is no one necessary ontology: all three are models of
what probes allow, not ontically privileged elementary constituents.
No claim that different perspective means different FUNDAMENTAL
underlying law; this model demonstrates different effective laws.

Known exact lumpability theory; not a GTRCM-derived law.
"""
import numpy as np
from math import exp,isclose
from scipy.linalg import expm

A=3.
B=1.
def generator():
    q=np.zeros((4,4))
    for i in range(4):
        q[i,(i+1)%4]=A
        q[i,(i-1)%4]=B
        q[i,i]=-(A+B)
    return q
def project_matrix(partition):
    T=np.zeros((4,len(partition)))
    for k,block in enumerate(partition):
        for i in block:T[i,k]=1
    assert np.allclose(T.sum(axis=1),1)
    return T
def lumpability(q,partition):
    T=project_matrix(partition)
    for block in partition:
        for i in block:
            for j in block:
                if not np.allclose(q[i,:]@T,q[j,:]@T):
                    return False,(i,j,q[i,:]@T,q[j,:]@T)
    return True,None

def main():
    q=generator()
    assert np.max(abs(q.sum(axis=1)))<1e-14
    parity=[[0,2],[1,3]]
    halves=[[0,1],[2,3]]
    pchk,bad=lumpability(q,parity)
    hchk,witness=lumpability(q,halves)
    assert pchk and not hchk
    assert tuple(witness[:2])==(0,1)
    assert np.allclose(witness[2],[-4,4]) is False # check below
    print('PARITY is strongly lumpable into autonomous 2-state rate4.')
    print('HALVES counterexample same current output: states',witness[0:2],
          'effective block derivatives',witness[2:])
    Qpar=np.array([[-4,4],[4,-4]],float)
    Tpar=project_matrix(parity)
    assert np.allclose(q@Tpar,Tpar@Qpar)
    for t in (.001,.01,.1,.25,1):
        P=expm(q*t)
        E=expm(Qpar*t)
        assert np.max(abs(P@Tpar-Tpar@E))<1e-12
        same_half_0=P[0,:]@project_matrix(halves)
        same_half_1=P[1,:]@project_matrix(halves)
        gap=abs(same_half_0[1]-same_half_1[1])
        if t<=.1:
            assert gap>0
        print('t',t,'P(halfOther | underlying 0)=',
              round(same_half_0[1],10),
              'P(halfOther | underlying 1)=',
              round(same_half_1[1],10),
              'difference=',round(gap,10))
    # Source 0 and1 both appear as half0 at t=0 but show distinct
    # derivative of observed expectation:
    T=project_matrix(halves)
    d0=(q@T)[0,1]
    d1=(q@T)[1,1]
    assert d0==B and d1==A
    # all state-source labels can be shifted if we correspondingly
    # shift the physical measurement interfaces: same physical report.
    for shift in range(4):
        perm=np.eye(4)[np.roll(np.arange(4),-shift),:]
        qp=perm@q@perm.T
        tp=perm@T
        assert np.allclose(qp@tp,perm@q@T)
    print('PASS exact operator intertwining for parity, fails for halves')
    print('CAVEAT: even parity Markov effective law depends on PHYSICAL probe'
          ' partition, and measurement backaction is ignored in this toy.')
    print('No mathematical evidence that any modeled relation has phenomenal qualia.')
if __name__=='__main__':main()
