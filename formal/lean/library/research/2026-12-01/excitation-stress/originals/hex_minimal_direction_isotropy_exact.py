#!/usr/bin/env python3
"""Minimal equal-speed, opposite-paired regular 2D direction set for
isotropy of velocity moments through rank 4; rank-6 obstruction at b=6.
An exact conditional geometric selection result, NOT derivation of
actual dimensionality, a Lorentz cone, gravity or unique microcollision.
"""
import sympy as S
theta=S.symbols('theta',real=True)
for n in (2,4,6,8,10,12):
    vel=[(S.cos(2*S.pi*j/n),S.sin(2*S.pi*j/n)) for j in range(n)]
    def moment(a,b):
        return S.simplify(sum(x**a*y**b for x,y in vel)/n)
    M2=(moment(2,0),moment(1,1),moment(0,2))
    M4=(moment(4,0),moment(2,2),moment(0,4))
    M6=(moment(6,0),moment(4,2),moment(2,4),moment(0,6))
    rank4_anis=S.simplify(M4[0]-3*M4[1])
    rank6_anis=S.simplify(M6[0]-5*S.Rational(1,16))
    print('N',n,'M2',M2,'M4',M4,'rank4_anis',rank4_anis,
          'M6',M6,'rank6_excess_xxxxxx',rank6_anis)
    if n==4:assert rank4_anis==S.Rational(1,2)
    if n>=6:
        assert rank4_anis==0
        assert M2==(S.Rational(1,2),0,S.Rational(1,2))
    if n==6:
        assert rank6_anis==S.Rational(1,32)
    if n>=8:
        assert rank6_anis==0
print('PASS minimal opposite-paired regular polygon with fourth-order isotropy: six directions')
print('PASS finite direction lattice not exactly isotropic: sixth moment for six has 1/32 angular excess')
