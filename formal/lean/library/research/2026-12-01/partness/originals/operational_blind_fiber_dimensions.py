#!/usr/bin/env python3
"""Kime R47: dimension of the unseen global-response fiber depends on
the ASSUMED physics class, not merely on the number of 'parts'.

CLASSICAL JUMP RATES:
 r(S), S nonempty subset of n binary coordinates, is a (2^n-1)-vector.
 All proper marginal-rate measurements determine
 m(U)=sum_{S containing U} r(S) for every proper nonempty U.
 The measurement matrix has rank 2^n-2 and kernel dimension exactly ONE,
 spanned by v(S)=(-1)^|S|. This is the R37 parity coupling.

QUANTUM (fixed n-qubit tensor factorization):
 Hermitian operators have an orthogonal Pauli string basis of dimension 4^n.
 All proper partial traces kill exactly the full-support Pauli strings
 (no identity on any tensor factor), a real subspace of dimension 3^n.
 n-qubit density-matrix positivity restricts possible perturbations but
 an interior full-rank state admits sufficiently small +/- perturbations
 along EACH such traceless Hermitian direction.
 Pure-state exceptional GHZ theorem is much stricter (R46, Walck-Lyons).

MARKOV SECOND-ORDER DIFFUSION:
 Well-posed exact singleton/pair generators reconstruct b_i and a_ij
 (R40). Thus the operator kernel in that assumed class is zero.

These are different representations, not a discovery of a single
substrate, and not a GTRCM GEN result.
"""
from itertools import product,islice
from functools import reduce
import numpy as np

I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],dtype=complex)
Y=np.array([[0,-1j],[1j,0]],dtype=complex)
Z=np.diag([1.,-1.]).astype(complex)
P=(I,X,Y,Z)

def bitrank(rows):
    piv={}
    for row in rows:
        while row:
            k=row.bit_length()-1
            if k in piv:row^=piv[k]
            else:
                piv[k]=row
                break
    return len(piv)

def jump_rate_rank(n):
    rows=[]
    for U in range(1,(1<<n)-1):
        row=0
        total=0
        for S in range(1,(1<<n)):
            if U & S == U:
                row |= (1<<(S-1))
                total+= -1 if S.bit_count()%2 else 1
        assert total==0
        rows.append(row)
    rank=bitrank(rows)
    assert rank==(1<<n)-2
    assert ((1<<n)-1)-rank==1
    return rank

def kron_paulis(labels):
    return reduce(np.kron,(P[j] for j in labels))

def partial_trace_op(A,n,keep):
    rest=tuple(i for i in range(n) if i not in keep)
    axes=keep+rest+tuple(n+i for i in keep)+tuple(n+i for i in rest)
    arr=A.reshape([2]*(2*n)).transpose(axes)
    k=1<<len(keep)
    d=1<<len(rest)
    arr=arr.reshape(k,d,k,d)
    return np.einsum('atbt->ab',arr)

def main():
    for n in range(3,9):
        rank=jump_rate_rank(n)
        print('n',n,'classical-rate dim=',(1<<n)-1,'proper-map rank=',rank,
              'kernel=1; quantum Hermitian dim=',4**n,
              'all-proper-partial-trace kernel=',3**n)
    checks=0
    for n in (3,4,5):
        allstrings=product((1,2,3),repeat=n)
        # n3,n4 full; for n5 a deterministic representative sample,
        # while exact basis dimension follows algebraically from trace(P)=0.
        strings=list(allstrings) if n<=4 else list(islice(allstrings,30))
        for labels in strings:
            A=kron_paulis(labels)
            assert abs(np.trace(A))<1e-10
            for mask in range(1,(1<<n)-1):
                keep=tuple(i for i in range(n) if mask&(1<<i))
                R=partial_trace_op(A,n,keep)
                assert np.max(abs(R))<1e-11,(n,labels,mask)
                checks+=1
        # One Pauli string with identity on coordinate n-1 must be
        # visible in the proper n-1 reduced subsystem.
        B=kron_paulis((1,)*(n-1)+(0,))
        reduced=partial_trace_op(B,n,tuple(range(n-1)))
        assert np.max(abs(reduced))>1
    print('PASS',checks,'explicit proper quantum partial trace zero tests')
    print('CLASSICAL R37 hidden-fiber dimension 1; QUANTUM arbitrary Hermitian'
          ' hidden-fiber dimension 3^n; DIFFUSION R40 conditional kernel dimension 0.')
    print('NEG: cannot infer a universal law-selection rule from the word delhet.')
    print('LIMIT: binary event catalogue, n-qubit factorization and 2nd-order'
          ' Markov diffusion structure were each independently ASSUMED.')
if __name__=='__main__':main()
