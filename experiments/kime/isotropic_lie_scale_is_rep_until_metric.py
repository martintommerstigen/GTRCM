#!/usr/bin/env python3
"""Kime R82: in an SO(3)-covariant noncommutative contact law,
every bracket [u,v]_k=k(u x v) with k != 0 has the SAME abstract
Lie algebra up to uncalibrated linear rescaling; k is a physically
identifiable scale ONLY if there is an independently justified
metric/control norm or source/clock baseline.

For k1,k2 nonzero, T=(k1/k2)I obeys
T([u,v]_k1)=[Tu,Tv]_k2. T is a Lie-algebra isomorphism.
For |k1/k2| !=1 it is not an isometry of the SAME chosen Euclidean
metric g(u,v)=u·v. The ratio of bracket size for orthonormal
unit controls e1,e2 is |k|, which needs actual physical calibration
to be meaningful. k=0 is genuinely abelian, not isomorphic k!=0.
Known Lie algebra theory; no metric, clock, gauge/Born or GR generated.
"""
from fractions import Fraction as F
from itertools import product
import sympy as s

BASIS=tuple(s.eye(3)[:,i] for i in range(3))
def B(k,u,v):return k*u.cross(v)
def main():
    checks=0
    ks=(F(-3),F(-1,2),F(1,3),F(1),F(2),F(5))
    vecs=list(BASIS)+[BASIS[0]+2*BASIS[1]-3*BASIS[2],
                        4*BASIS[0]-BASIS[2]]
    for k1,k2 in product(ks,repeat=2):
        c=s.Rational(k1.numerator,k1.denominator)/s.Rational(k2.numerator,k2.denominator)
        T=c*s.eye(3)
        assert T.det()!=0
        for u,v in product(vecs,repeat=2):
            assert T*B(s.Rational(k1.numerator,k1.denominator),u,v)==B(s.Rational(k2.numerator,k2.denominator),T*u,T*v)
            checks+=1
        isometry=(T.T*T==s.eye(3))
        assert isometry ==(abs(k1)==abs(k2))
    # k=0 no nonzero commutators, while k!=0 spans all R3.
    for k in ks:
        Bs=[B(s.Rational(k.numerator,k.denominator),BASIS[i],BASIS[j])
            for i,j in ((0,1),(1,2),(2,0))]
        assert s.Matrix.hstack(*Bs).rank()==3
    assert all(B(0,u,v)==s.zeros(3,1) for u,v in product(vecs,repeat=2))
    print('PASS',checks,'exact Lie-algebra isomorphism under rescaling checks')
    print('All nonzero k have equivalent abstract algebra, but fixed g and unit controls make'
          ' bracket magnitudes |k| physically distinct.')
    print('k=0 abelian = genuinely different algebra (commutator ideal dimension zero).')
    print('NEG: isotropy + Jacobi + noncommutativity do NOT determine a numerical coupling scale.')
    print('LIMIT: SO3 action, vector norm, physical unit calibration and access fields REP.')
if __name__=='__main__':main()
