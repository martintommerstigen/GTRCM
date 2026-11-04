#!/usr/bin/env python3
"""Kime R24: the same integrated field proxy can imply different inertia.

Canonical field kinetic completion T=1/2 ∫(∂t phi)^2 dx, traveling collective
coordinate phi(x-X(t)). This ASSUMES a field, x, integration measure, kinetic
term and smooth profile -- none generated from GTRCM ontology.
A Gaussian profile chosen with ∫phi²dx=1 has translational coefficient
M_trans=∫(∂x phi)²dx=1/(2*w²).
GTRCM priority: October NEGATIVE_RESULTS.md independent profile counterexample.
"""
from math import exp,sqrt,pi,isclose

def calc(width,N=20000):
    A=1/sqrt(width*sqrt(pi))
    L=10*width
    dx=2*L/N
    charge=inertia=0.
    for j in range(N+1):
        x=-L+dx*j
        phi=A*exp(-.5*(x/width)**2)
        dphi=-x/(width*width)*phi
        weight=.5 if j==0 or j==N else 1.
        charge+=weight*phi*phi*dx
        inertia+=weight*dphi*dphi*dx
    return charge,inertia

def main():
    data=[]
    for w in (.5,1,2,4,8):
        q,I=calc(w)
        assert isclose(q,1,rel_tol=1e-9,abs_tol=1e-9)
        assert isclose(I,1/(2*w*w),rel_tol=1e-9,abs_tol=1e-9)
        data.append((w,q,I))
        print('width=%4g integrated_proxy=%0.12f response_inertia=%0.12f'%(w,q,I))
    assert isclose(data[0][2]/data[-1][2],256)
    print('inertial coefficient ratio narrow vs broad at same integrated proxy: 256')
    print('NEG: shared change/field amount cannot define inertia, geometry matters')
    print('LIMIT: pre-given spatial metric and scalar field kinetic completion REP.')
if __name__=='__main__':main()
