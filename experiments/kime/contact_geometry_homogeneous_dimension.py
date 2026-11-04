#!/usr/bin/env python3
"""Kime R72: access-generated geometry can have different topological
and operational scaling dimensions without any extra substrate.

Assume the R71 Heisenberg control flows A,B on ambient R^3,
A=partial_x - y/2 partial_z, B=partial_y + x/2 partial_z.
Under anisotropic dilation D_s(x,y,z)=(s x,s y,s² z),
D_s A_t = A_(s*t) D_s and same for B, exactly.
A rectangular AB commutator loop with sides a,b returns x,y
to start and yields z=ab; control input length 2(a+b) (for a,b>0).
For fixed z>0, AM-GM gives minimum rectangular-loop length 4 sqrt(z).
The Jacobian det D_s=s^4, so homogeneous dimension Q=4
despite ambient topological dimension 3 (standard Heisenberg/Carnot fact).
This does NOT infer 3+1 spacetime: smooth R3 and contact access and
length convention were all GIVEN, not generated from GTRCM.
"""
from fractions import Fraction as F
from itertools import product
from math import isclose,sqrt

def dilation(s,r):
    x,y,z=r
    return (s*x,s*y,s*s*z)

def A(r,t):
    x,y,z=r
    return x+t,y,z-y*t/2

def B(r,t):
    x,y,z=r
    return x,y+t,z+x*t/2

def rectangle(r,a,b):
    for fn,t in ((A,a),(B,b),(A,-a),(B,-b)):
        r=fn(r,t)
    return r

def main():
    tested=0
    coords=(F(1,3),F(-1,2),F(7,5))
    for s,t,x,y,z in product((F(1,3),F(1),F(2),F(7,2)),
                              (F(-2),F(-1,3),F(1,5),F(3)),
                              (F(0),F(3,7)),
                              (F(0),F(-1,4)),
                              (F(0),F(5,3))):
        r=(x,y,z)
        assert dilation(s,A(r,t))==A(dilation(s,r),s*t)
        assert dilation(s,B(r,t))==B(dilation(s,r),s*t)
        assert dilation(s,rectangle(r,t,t))==rectangle(dilation(s,r),s*t,s*t)
        tested+=1
    assert tested==4*4*2*2*2
    for a,b in ((F(1,10),F(1,10)),(F(1,5),F(1,20)),(F(1,4),F(1,25))):
        out=rectangle((F(0),)*3,a,b)
        assert out==(0,0,a*b)
        length=2*(a+b)
        assert float(length)>=4*sqrt(float(a*b))-1e-13
        print("rectangle a,b",str(a),str(b),"z",str(a*b),"control cost",str(length))
    for s in (F(1,10),F(1,2),F(1),F(2),F(3)):
        jacobian=s*s*s*s
        assert jacobian==s**4
        print("dilation factor",s,"Jacobian/volume factor",jacobian)
    print('PASS',tested,'exact anisotropic dilation-equivariance identities')
    print('Topological dimension 3; standard Carnot-Caratheodory Hausdorff dimension 4.')
    print('This is a conditional contact-geometry counterexample to assuming'
          ' operational geometric dimension must match coordinate count.')
    print('LIMIT: this is not a proof of actual world spatial dimension or relativity.')
if __name__=='__main__':main()
