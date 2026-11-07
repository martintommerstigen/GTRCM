#!/usr/bin/env python3
"""Riss R16b: one hidden coherent contact breaks a trimer-only bound.

A real 4-site Hermitian Hamiltonian (except a Peierls phase) is perfectly unitary.
A 3-site model that omits site 3 misreads a physically accessible extra path.
All results are REPRESENTATIONAL model tests, not new empirical observations.
"""
from __future__ import annotations
import cmath
import math


def matmul(a,b):
    n=len(a)
    return [[sum(a[i][k]*b[k][j] for k in range(n)) for j in range(n)]
            for i in range(n)]


def evolution(h, t):
    n=len(h)
    acc=[[complex(i == j) for j in range(n)] for i in range(n)]
    term=[row.copy() for row in acc]
    for k in range(1,65):
        term=matmul(term,h)
        term=[[z*(-1j*t/k) for z in row] for row in term]
        for i in range(n):
            for j in range(n):
                acc[i][j]+=term[i][j]
    return acc


def hermitian_network(n, edge_values):
    h=[[0j for _ in range(n)] for _ in range(n)]
    for i,j,value in edge_values:
        assert i != j
        h[i][j]=complex(value)
        h[j][i]=complex(value).conjugate()
    return h


def skew(h,t):
    u=evolution(h,t)
    return abs(u[1][0])**2-abs(u[0][1])**2


def formal_cubic(h):
    # The universal Hermitian short-time coefficient for a directed i=0,j=1:
    # 2*Im[ H_01 * (H^2)_10 ]. Every 2-step path contributes.
    n=len(h)
    return 2*(h[0][1]*sum(h[1][k]*h[k][0] for k in range(n))).imag


def run():
    checks=0
    def ck(name,value):
        nonlocal checks
        if not value:
            raise AssertionError(name)
        checks+=1

    # Same observed 0-1,1-2,2-0 edge magnitudes, but an unseen fourth site
    # adds another 1->3->0 path with the same oriented phase.
    edges=[(0,1,1j),(1,2,1),(2,0,1)]
    tri=hermitian_network(3,edges)
    four=hermitian_network(4,edges+[(1,3,1),(3,0,1)])
    ck('Three-site cubic coefficient = 2', abs(formal_cubic(tri)-2)<1e-12)
    ck('Four-site cubic coefficient = 4', abs(formal_cubic(four)-4)<1e-12)
    ck('Trimer-only bound is violated if used on 4-site model',
       abs(formal_cubic(four)) > 2*abs(four[0][1]*four[1][2]*four[2][0]))
    ck('Both matrices Hermitian',
       all(abs(h[i][j]-h[j][i].conjugate())<1e-12
           for h in (tri,four) for i in range(len(h)) for j in range(len(h))))
    for h in (tri,four):
        for t in (.025,.05,.10):
            u=evolution(h,t)
            n=len(h)
            for j in range(n):
                ck('Unitarity / probability normalization',
                   abs(sum(abs(u[i][j])**2 for i in range(n))-1)<2e-12)
        for t in (.08,.04,.02):
            val=skew(h,t)/t**3
            ck('Cubic coefficient recovery at small t',
               abs(val-formal_cubic(h))<6*t*t)

    # A newly enabled extra contact is a change in the actual repertoire,
    # not just a relabeling of an old measured quantity.
    for strength in (0.,.25,.5,1.):
        test=hermitian_network(4,edges+[(1,3,strength),(3,0,strength)])
        ck('Additional path contributes proportionally to strength squared',
           abs(formal_cubic(test)-(2+2*strength**2))<1e-12)

    print('Riss R16b: PASS',checks,'formal checks')
    print('3-site coefficient:',formal_cubic(tri))
    print('4-site coefficient:',formal_cubic(four))
    print('Same three measured edge strengths, but omitted second coherent path.')
    print('A violated trimer bound does not violate quantum mechanics.')

if __name__=='__main__':
    run()
