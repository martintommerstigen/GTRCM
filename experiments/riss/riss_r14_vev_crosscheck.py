#!/usr/bin/env python3
"""Independent Riss cross-check of Vev's finite example and a quantum-instrument control.

All structures are explicitly assumed representations, not an ontology of P0.
Status: mathematical DEM/known quantum instrument mathematics, not empirical GEN.
"""
from fractions import Fraction as F
from itertools import product

OUT = (0, 0, 1)
MOVE = {'a': (0, 2, 2), 'b': (0, 1, 2)}

def trace(initial, word):
    state = initial
    outputs = []
    for action in word:
        outputs.append(OUT[state])   # observe AND transform in one instrument step
        state = MOVE[action][state]
    return tuple(outputs), state

def trace_after(initial, word):
    """Alternative instrument convention: record the response after each contact."""
    state = initial
    outputs = []
    for action in word:
        state = MOVE[action][state]
        outputs.append(OUT[state])
    return tuple(outputs), state

def matmul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))

def trans(a):
    return tuple(tuple(a[j][i] for j in range(2)) for i in range(2))

def trace_mat(a):
    return a[0][0]+a[1][1]

def sandwich(k, rho):
    return matmul(matmul(k, rho), trans(k))

ZERO = F(0); ONE=F(1); HALF=F(1,2)
P0=((ONE,ZERO),(ZERO,ZERO))
P1=((ZERO,ZERO),(ZERO,ONE))
X=((ZERO,ONE),(ONE,ZERO))
A=(P0,P1)
B=(matmul(X,P0),matmul(X,P1))
RHO_PLUS=((HALF,HALF),(HALF,HALF))
RHO_ZERO=P0
RHO_ONE=P1

def check_instruments():
    checks=0
    # Identical effects for all prepared density operators, since K^T K identical.
    for i in range(2):
        assert matmul(trans(A[i]), A[i]) == matmul(trans(B[i]), B[i])
        checks+=1
    assert matmul(trans(A[0]),A[0]) == P0
    assert matmul(trans(A[1]),A[1]) == P1
    checks+=2
    for rho in (RHO_ZERO,RHO_ONE,RHO_PLUS):
        for i in range(2):
            assert trace_mat(sandwich(A[i],rho)) == trace_mat(sandwich(B[i],rho))
            checks+=1
    for i in range(2):
        for j in range(2):
            # Joint first outcome i, second Z outcome j.
            pa=trace_mat(sandwich(P0 if j==0 else P1, sandwich(A[i],RHO_PLUS)))
            pb=trace_mat(sandwich(P0 if j==0 else P1, sandwich(B[i],RHO_PLUS)))
            assert pa == (HALF if i==j else ZERO)
            assert pb == (HALF if i!=j else ZERO)
            checks+=2
    # If the first record is not retained, both second Z marginal distributions
    # for |+> are (1/2, 1/2): distinguishability depends on an available contact.
    for j in range(2):
        marginal_a=sum(trace_mat(sandwich(P0 if j==0 else P1, sandwich(A[i],RHO_PLUS))) for i in range(2))
        marginal_b=sum(trace_mat(sandwich(P0 if j==0 else P1, sandwich(B[i],RHO_PLUS))) for i in range(2))
        assert marginal_a==marginal_b==HALF
        checks+=1
    return checks

def check_vev():
    checks=0
    for n in range(1,13):
        words=tuple(product('ab',repeat=n))
        count=sum(trace(0,w)[0] != trace(1,w)[0] for w in words)
        assert count == 2**n-2  # iff 'a' appears before the final action
        checks += 1
        for w in words:
            expected = 'a' in w[:-1]
            assert (trace(0,w)[0] != trace(1,w)[0]) == expected
            checks+=1
    # Changing the response-within-contact convention moves first visibility:
    # post-contact output separates after a, not only at the next contact.
    for n in range(1,11):
        words=tuple(product('ab',repeat=n))
        count=sum(trace_after(0,w)[0] != trace_after(1,w)[0] for w in words)
        assert count == 2**n-1
        checks+=1
    # The two immediate responses are exactly the same for either initial state.
    for action in 'ab':
        assert trace(0,action)[0]==trace(1,action)[0]
        checks+=1
    # Enabledness is an input to the model, not equivalent to a no-response outcome:
    # if only b is enabled forever, the two states remain indistinguishable.
    for n in range(1,13):
        assert trace(0,'b'*n)[0]==trace(1,'b'*n)[0]
        checks+=1
    return checks

def main():
    finite=check_vev()
    quantum=check_instruments()
    print('VEV FINITE pre-contact', {n: 2**n-2 for n in range(1,9)})
    print('VEV FINITE post-contact', {n: 2**n-1 for n in range(1,9)})
    print('VEV finite checks PASS',finite)
    print('Quantum instrument checks PASS',quantum)
    print('Same first POVM for A/B; joint first+second Z distribution disjoint for |+>.')
    print('Marginal second Z after forgetting record still identical for |+>.')
    print('NEG: same first response != same continuation; potential probe != actual accessible probe; functional distinction != phenomenal proof.')

if __name__=='__main__':main()
