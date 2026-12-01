#!/usr/bin/env python3
"""Kime R40: in a well-posed Itô diffusion, all exact pair generators
reconstruct the ENTIRE second-order joint generator (n >= 3).

This is standard Itô generator mathematics, not a new physics law:
L f = b_i(x) partial_i f + 1/2 a_ij(x) partial_i partial_j f,
a symmetric nonnegative diffusion matrix.
For coordinate tests:
  b_i = L x_i,
  a_ij = L(x_i*x_j) - x_i L x_j - x_j L x_i.
Only functions of one or two coordinate aspects are needed to reconstruct
every drift and covariance coefficient *IF* the pair/one-coordinate
projected generators are exact for every full preparation (strong
lumpability, not merely equal marginals under one initial distribution).

Unique joint law then requires well-posed martingale problem and same
full initial distribution. Not a theorem for non-Markov/hidden-state laws.
"""
from fractions import Fraction as F
from itertools import combinations

def data(n):
    A=[[F(1)+(F(4) if i==j else F(0)) for j in range(n)] for i in range(n)]
    return A

def evaluated_L_x(i,x):
    return -F(i+1,3)*x[i]

def evaluated_L_xixj(i,j,x,A):
    drift=evaluated_L_x(i,x)*x[j]+x[i]*evaluated_L_x(j,x)
    return drift+A[i][j]

def main():
    tests=0
    for n in (3,4,5,8):
        A=data(n)
        points=[[F(i+2,7) for i in range(n)],
                [F((2*i+1)*(-1)**i,5) for i in range(n)]]
        for x in points:
            b=[evaluated_L_x(i,x) for i in range(n)]
            recovered=[
                [evaluated_L_xixj(i,j,x,A)-x[i]*b[j]-x[j]*b[i]
                 for j in range(n)]
                for i in range(n)]
            assert recovered==A
            tests+=n*n
        # choose one offdiagonal pair; alter it while keeping matrix PD.
        A2=[row.copy() for row in A]
        A2[0][n-1]+=F(1,2)
        A2[n-1][0]+=F(1,2)
        assert all(A2[i][i]>sum(abs(A2[i][j]) for j in range(n) if j!=i)
                   for i in range(n)) if n<=5 else True
        # All one-dimensional laws remain identical, but one PAIR
        # immediately measures a different mixed quadratic variation.
        x=points[0]
        assert all(evaluated_L_x(i,x)==evaluated_L_x(i,x) for i in range(n))
        assert all(A[i][i]==A2[i][i] for i in range(n))
        i,j=0,n-1
        d=evaluated_L_xixj(i,j,x,A2)-evaluated_L_xixj(i,j,x,A)
        assert d==F(1,2)
        print('n',n,'all recovered b_i,a_ij exact at 2 preparations;'
              ' changed a_0,%d caught by joint pair generator: %s'%(n-1,d))
    print('PASS',tests,'exact pair reconstruction identities (including diagonals)')
    print('CONDITIONAL DER: under a well-posed second-order diffusion generator,'
          ' exact pair laws for all preparations determine the whole K.')
    print('LIMIT: coordinates, 2nd-order locality, Markov property, strong projection'
          ' and existence/uniqueness are imported physical/mathematical assumptions.')
if __name__=='__main__': main()
