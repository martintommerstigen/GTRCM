#!/usr/bin/env python3
"""Kime R58: different relative-field CONTACT structures may have
identical FULL effective mass-squared normal-mode spectra.

Enumerate all 2^15 labelled simple n=6 graphs and collect Laplacian
eigenvalues. Find two NONISOMORPHIC graphs with same eigenvalues, using
distinct degree sequences as a quick definitive non-isomorphism witness.
SymPy characteristic polynomials will then confirm EXACT equality.
This is known graph spectral nonidentifiability, not new mathematics.
"""
from itertools import combinations
from collections import defaultdict
from math import isclose
import numpy as np
import sympy as s

def edges_for(n,mask):
    edges=list(combinations(range(n),2))
    return tuple(edge for j,edge in enumerate(edges) if mask>>j&1)

def L_for(n,edges):
    L=np.zeros((n,n),int)
    for i,j in edges:
        L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
    return L

def main():
    n=6;possible=n*(n-1)//2
    buckets={}
    graphcount=0
    found=None
    for mask in range(1<<possible):
        edges=edges_for(n,mask)
        La=L_for(n,edges)
        spectral_key=tuple(np.round(np.linalg.eigvalsh(La),8))
        deg=tuple(sorted(np.diag(La).tolist()))
        if spectral_key in buckets:
            for old_mask, olddeg in buckets[spectral_key]:
                if olddeg!=deg:
                    old_edges=edges_for(n,old_mask)
                    old_L=L_for(n,old_edges)
                    # numerical candidate; check exact charpoly next
                    z=s.symbols('z')
                    a=s.Matrix(old_L.tolist()).charpoly(z).as_expr()
                    b=s.Matrix(La.tolist()).charpoly(z).as_expr()
                    if s.expand(a-b)==0:
                        found=(old_mask,mask,old_edges,edges,olddeg,deg,
                               a,spectral_key)
                        break
        if found: break
        buckets.setdefault(spectral_key,[]).append((mask,deg))
        graphcount+=1
    if not found:
        print('NEG: no degree-distinct exactly Laplacian-cospectral n=6 pair among',
              graphcount,'tested graph masks. Need isomorphism check or n=7.')
        return
    ma,mb,ea,eb,da,db,poly,vals=found
    assert da!=db
    assert len(ea)==len(eb)
    print('FOUND exact Laplacian-cospectral but non-isomorphic graph pair')
    print('n=6 scanned',graphcount,'of',1<<possible)
    print('graph A mask',ma,'edges',ea,'sorted vertex degrees',da)
    print('graph B mask',mb,'edges',eb,'sorted vertex degrees',db)
    print('exact characteristic polynomial:',s.factor(poly))
    print('mass² eigenvalues at kappa=1:',vals)
    print('Each has SAME normal-mode masses under R56 but different contact graph.')
    print('PASS exact rational characteristic polynomial; distinct degree sequences'
          ' prove nonisomorphism.')
    print('LIMIT: simple unweighted graph, quadratic scalar wave and chosen kappa'
          ' assumed. Other probes may distinguish these structures.')
if __name__=='__main__':main()
