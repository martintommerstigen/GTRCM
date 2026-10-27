#!/usr/bin/env python3
"""Conditional massless spin-2 gauge selection audit, not GTRCM-GEN.
SymPy symbolic Fourier-space algebra; Euclidean polynomial indices for
signature-independent coefficient ratios. Original wider script in chat.
"""
import sympy as s
from itertools import combinations_with_replacement
a,b,c,d=s.symbols('a b c d')
h=s.symbols('h0:10')
x=s.symbols('xi0:4')
H=s.zeros(4)
for z,(i,j) in zip(h,combinations_with_replacement(range(4),2)):
    H[i,j]=H[j,i]=z
def quadratic(Y,p,coef=(a,b,c,d)):
    A,B,C,D=coef
    p2=(p.T*p)[0]
    yp=Y*p
    return s.expand(A*p2*s.trace(Y*Y)+B*(yp.T*yp)[0]+C*(p.T*Y*p)[0]*s.trace(Y)+D*p2*s.trace(Y)**2)
for coords in [(1,2,3,4),(1,0,0,0),(1,1,0,0),(2,3,5,7),(3,-2,1,4)]:
    p=s.Matrix(coords); xi=s.Matrix(x);dg=p*xi.T+xi*p.T
    delta=s.expand(quadratic(H+dg,p)-quadratic(H,p)-quadratic(dg,p))
    eq=[delta.coeff(z).coeff(q) for z in h for q in x]
    M,_=s.linear_eq_to_matrix(eq,[a,b,c,d])
    assert M.rank()==3
    assert s.linsolve(eq,[a,b,c,d])=={(-d,2*d,-2*d,d)}
    fp=(s.Rational(-1,2),1,-1,s.Rational(1,2))
    assert s.expand(quadratic(H+dg,p,fp)-quadratic(H,p,fp))==0
    assert s.hessian(quadratic(H,p,fp),s.Matrix(h)).rank()==6
    assert s.hessian(quadratic(H,p,(1,0,0,0)),s.Matrix(h)).rank()==10
print("PASS five Fourier p: gauge constraints rank 3; unique Fierz-Pauli up to scale")
print("PASS gauge Hessian rank 6 of 10 symmetric modes, versus naive rank 10")
print("NOT DERIVED: 3+1 spacetime, physical gauge, helicity-two, universal gravity, Born")
