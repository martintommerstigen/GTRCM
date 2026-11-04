#!/usr/bin/env python3
"""Kime R18: finite matrix witness of Weinberg 1964 soft graviton argument.

WARNING: Lorentz invariance, scattering S-matrix, massless spin-2 and
soft-gauge invariance already IMPORTED. This is a conditional derivation of
equal couplings for one generic 2->2 event, NOT generation of gravitons.
c=1, incoming p=(5,+/-3,0); outgoing p=(5,0,+/-3).
"""
from fractions import Fraction

def rref(a):
    a=[[Fraction(v) for v in row] for row in a]
    rows=len(a)
    cols=len(a[0])
    pivots=[]
    r=0
    for c in range(cols):
        q=next((i for i in range(r,rows) if a[i][c]!=0),None)
        if q is None: continue
        a[r],a[q]=a[q],a[r]
        inv=a[r][c]
        a[r]=[v/inv for v in a[r]]
        for j in range(rows):
            if j==r: continue
            mul=a[j][c]
            a[j]=[v-mul*w for v,w in zip(a[j],a[r])]
        pivots.append(c)
        r+=1
        if r==rows: break
    return a,pivots

def nullspace(a):
    rr,pivots=rref(a)
    n=len(rr[0])
    free=[i for i in range(n) if i not in pivots]
    basis=[]
    for f in free:
        v=[Fraction(0)]*n
        v[f]=1
        for r,p in enumerate(pivots):
            v[p]=-rr[r][f]
        basis.append(v)
    return basis

def main():
    # Signed p_i column vectors: incoming + and outgoing -.
    # Spin 2 soft Ward identity ∑ eta_i * g_i * p_i = 0.
    ward2=[
        [ 5, 5,-5,-5],    # energy
        [ 3,-3, 0, 0],    # spatial x
        [ 0, 0,-3, 3],    # spatial y
    ]
    ns2=nullspace(ward2)
    assert ns2 == [[Fraction(1)]*4],ns2
    print('spin 2 conditional Ward nullspace dimension:',len(ns2))
    print('unique 2->2 coupling ratios:',[str(x) for x in ns2[0]])

    # Spin-1 Ward identity is only sum of conserved signed charges.
    ward1=[[1,1,-1,-1]]
    ns1=nullspace(ward1)
    assert len(ns1)==3
    print('spin 1 Ward nullspace dimension:',len(ns1))
    assert all(sum(v[i]*ward1[0][i] for i in range(4))==0 for v in ns1)

    # Check the chosen p are on shell with m^2=5^2-3^2=16
    momenta=((5,3,0),(5,-3,0),(5,0,3),(5,0,-3))
    for E,x,y in momenta:
        assert E*E-x*x-y*y==16
    print('on-shell relativistic energy momenta all m=4 and conserve four-momentum: PASS')
    print('UNIVERSALITY is a consequence only after massless helicity-2, Lorentz soft-factor, and gauge Ward identity.')
    print('NOT DERIVED: why physical reality has this sector, coupling G, metric, 3+1D or nonlinear GR.')
if __name__=='__main__':
    main()
