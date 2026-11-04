#!/usr/bin/env python3
"""Kime R77: Heisenberg contact geometry R71-75 has a Green-function
profile fundamentally distinct from 3-dimensional Euclidean Newton
potential under the NATURAL sublaplacian of those chosen controls.

Given A=d_x-y/2*d_z, B=d_y+x/2*d_z, Δ_H=A²+B².
Homogeneous dimension Q=4. For N=((x²+y²)²+16z²)^(1/4),
U=N^(2-Q)=((x²+y²)²+16z²)^(-1/2) is Δ_H-harmonic away
from origin. On z=y=0, U=1/x², horizontal force magnitude 2/x³.
Euclidean 3D Δ_E fundamental solution is 1/r with force 1/r².
This is known Folland-Green potential for H^1, not new physics.
The differential operator and source law were both ASSUMED; the
point is a strict negative control against '3 coordinates=>1/r'.
"""
import sympy as sp
x,y,z,s=sp.symbols('x y z s',real=True)
def A(f):return sp.diff(f,x)-y*sp.diff(f,z)/2
def B(f):return sp.diff(f,y)+x*sp.diff(f,z)/2
def lapH(f):return sp.simplify(sp.factor(A(A(f))+B(B(f))))
def main():
    rho=(x*x+y*y)**2+16*z*z
    u=rho**sp.Rational(-1,2)
    residual=lapH(u)
    assert residual==0,residual
    scaled=sp.simplify(u.subs({x:s*x,y:s*y,z:s*s*z})/u)
    assert scaled==s**(-2) or sp.simplify(scaled-s**(-2))==0
    axis=sp.simplify(u.subs({y:0,z:0}))
    gradient=sp.simplify(sp.diff(axis,x))
    # x>0 specialization |x| ambiguity disappears at integer test samples.
    assert sp.simplify(axis-1/(x*x))==0
    assert sp.simplify(gradient+2/x**3)==0
    # Euclidean 3D harmonicity directly independently check
    a,b,c=sp.symbols('a b c',real=True)
    r2=a*a+b*b+c*c
    euclid=r2**sp.Rational(-1,2)
    lapE=sp.simplify(sp.diff(euclid,a,2)+sp.diff(euclid,b,2)+sp.diff(euclid,c,2))
    assert lapE==0
    for r in (1,2,4,8,16):
        h=sp.Rational(1,r*r)
        newt=sp.Rational(1,r)
        print('r=',r,'Heisenberg ΔH Green on horizontal axis=',h,
              'Euclidean3 Δ Green=',newt,
              'horizontal force H magnitude=',sp.Rational(2,r**3),
              'E3 force=',sp.Rational(1,r*r))
    print('PASS exact Sympy harmonicity, -2 homogeneity, 1/r² vs 1/r and gradients')
    print('NEG: three coordinate labels do not imply 3-dimensional Newton Coulomb falloff.')
    print('LIMIT: assumed Heisenberg transport ΔH, noncompact point source,'
          ' gauge norm, not actual solar-system gravity or Einstein spacetime.')
if __name__=='__main__':main()
