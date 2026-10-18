#!/usr/bin/env python3
"""Kaja Rolf: exact finite checks for context-dependent individuation.
REP/DER only. No GTRCM ontology or Born-rule derivation.
"""
from fractions import Fraction as Q
from itertools import product
import numpy as np

def marginal_table(p):
    return {(x,y): (p/2 if x!=y else (1-p)/2)
            for x,y in product((0,1),repeat=2)}

def witness_triangle():
    triples=list(product((0,1),repeat=3))
    assert {sum(x[i]!=x[(i+1)%3] for i in range(3))
            for x in triples}=={0,2}
    for p in (Q(0),Q(1,2),Q(2,3)):
        w={x: ((1-Q(3)*p/2)/2 if len(set(x))==1 else p/4)
           for x in triples}
        assert sum(w.values())==1 and min(w.values())>=0
        for i,j in ((0,1),(1,2),(2,0)):
            t=marginal_table(p)
            assert all(sum(v for x,v in w.items() if (x[i],x[j])==pair)==value
                       for pair,value in t.items())
    p=Q(3,4)
    signed={x: ((1-Q(3)*p/2)/2 if len(set(x))==1 else p/4)
            for x in triples}
    assert min(signed.values())==-Q(1,16)
    assert sum(-v for v in signed.values() if v<0)==Q(1,8)
    assert 3*p>2
    print("Triangle: no positive global joint at p=3/4; threshold=2/3")

def quantum_square():
    I=np.eye(2,dtype=complex)
    X=np.array([[0,1],[1,0]],complex)
    Y=np.array([[0,-1j],[1j,0]],complex)
    Z=np.diag([1,-1]).astype(complex)
    k=np.kron
    sq=[[k(X,I),k(I,X),k(X,X)],
        [k(I,Y),k(Y,I),k(Y,Y)],
        [k(X,Y),k(Y,X),k(Z,Z)]]
    groups=[sq[i] for i in range(3)]+[[sq[i][j] for i in range(3)] for j in range(3)]
    signs=[1,1,1,1,1,-1]
    for g,s in zip(groups,signs):
        assert all(np.allclose(a@b,b@a) for a in g for b in g)
        assert np.allclose(g[0]@g[1]@g[2],s*np.eye(4))
    scores=[]
    for vals in product((-1,1),repeat=9):
        a=[vals[3*i:3*i+3] for i in range(3)]
        ps=[a[i][0]*a[i][1]*a[i][2] for i in range(3)]
        ps +=[a[0][j]*a[1][j]*a[2][j] for j in range(3)]
        scores.append(sum(z*y for z,y in zip(signs,ps)))
    assert len(scores)==512 and max(scores)==4
    print("Peres-Mermin: classical 512 assignments max 4; ideal operator sum 6")

if __name__=="__main__":
    witness_triangle()
    quantum_square()
    print("PASS: representational checks only")
