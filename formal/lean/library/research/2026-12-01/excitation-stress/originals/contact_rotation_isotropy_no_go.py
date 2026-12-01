#!/usr/bin/env python3
"""Kime R81: an H^1 contact bracket with distinguished derived vertical
direction is NOT an SO(3)-isotropic spatial Lie algebra.

Given V=R^3, Heisenberg bracket
 [u,v]_H=(u_x v_y-u_y v_x)e_z.
SO(3) rotation covariance demands R[u,v]=[Ru,Rv] for EVERY rotation.
This fails when rotations mix e_z (central direction) with e_x/e_y.
A rotation that exchanges x and z cannot preserve the bracket:
[R e1,R e2]_H=0 but R[e1,e2]_H=R e3 !=0.
Contrast rotationally covariant cross-product bracket
 [u,v]_so3=u cross v, which satisfies full SO(3) covariance,
Jacobi, and is noncommutative.

This does NOT say physical space must itself be the R71 contact algebra:
external observable spatial isotropy or emergent coarse-grained rotations
could be different from primitive contact automorphism invariance.
Known Lie algebra/representation theory; not GTRCM-generated GR.
"""
from itertools import permutations,product
import sympy as s
E=tuple(s.eye(3)[:,j] for j in range(3))
def cross(u,v):return u.cross(v)
def H(u,v):return (u[0]*v[1]-u[1]*v[0])*E[2]
def so3(u,v):return u.cross(v)
def rotations():
    mats=[]
    for perm in permutations(range(3)):
        for signs in product((-1,1),repeat=3):
            R=s.zeros(3)
            for i,j in enumerate(perm):R[j,i]=signs[i]
            if R.det()==1:
                assert R.T*R==s.eye(3)
                mats.append(R)
    assert len(mats)==24
    return mats
def covariant(R,br):
    for u,v in product(E,repeat=2):
        if R*br(u,v)!=br(R*u,R*v):
            return False
    return True
def jacobi(br,u,v,w):
    return br(u,br(v,w))+br(v,br(w,u))+br(w,br(u,v))
def main():
    rots=rotations()
    Hrot=[R for R in rots if covariant(R,H)]
    Srot=[R for R in rots if covariant(R,so3)]
    assert len(Hrot)==8
    assert len(Srot)==24
    assert all(R*E[2] in (E[2],-E[2]) for R in Hrot)
    for br in (H,so3):
        for u,v,w in product((E[0],E[1],E[2],E[0]+E[1],E[1]+E[2]),repeat=3):
            assert jacobi(br,u,v,w)==s.zeros(3,1)
    # Example R: rotate +90 around y, maps e1 to -e3, e3 to e1
    R=s.Matrix([[0,0,1],[0,1,0],[-1,0,0]])
    assert R.det()==1 and R.T*R==s.eye(3)
    left=R*H(E[0],E[1])
    right=H(R*E[0],R*E[1])
    assert left!=right and right==s.zeros(3,1)
    assert R*so3(E[0],E[1])==so3(R*E[0],R*E[1])
    print('24 signed permutation proper rotations, Heisenberg equivariant',len(Hrot),
          'so3/cross equivariant',len(Srot))
    print('rotation mixing center into horizontal: R[ex,ey]_H=',tuple(left),
          '[Rex,Rey]_H=',tuple(right))
    print('PASS all rotational covariance comparisons and 250 exact Jacobi checks')
    print('NEG: nonzero Heisenberg contact bracket cannot be directly interpreted'
          ' as fully 3D spatially isotropic physical tangent bracket.')
    print('LIMIT: assumes actual spatial rotations act linearly on V=R^3'
          ' and must preserve the chosen microscopic contact bracket.')
if __name__=='__main__':main()
