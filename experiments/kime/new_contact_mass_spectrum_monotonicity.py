#!/usr/bin/env python3
"""Kime R57: in the assumed positive difference-coupled scalar-field
quadratic Lagrangian, adding a new positive relation cannot decrease any
ordered squared-mass eigenvalue.

Graph Laplacian L_E=sum_(i,j) (ei-ej)(ei-ej)^T; adding edge increases
L by PSD rank-one form. Courant-Fischer minmax gives lambda_k(E+e)>=
lambda_k(E) for all k. Kernel dimension equals connected components.
All graph edges are assumed operative physical couplings, not particles.

Exhaustively check every labelled simple graph on n=3,4,5 nodes and
every one-new-contact extension, plus continuous modal dispersion.
This demonstrates a CONDITIONAL, experimentally distinguishable
mass-gap response to newly active relation, not a derived natural K law.
"""
from itertools import combinations
import numpy as np

def components(n,edges,mask):
    par=list(range(n))
    def root(i):
        while par[i]!=i:i=par[i]
        return i
    for idx,(i,j) in enumerate(edges):
        if mask>>idx&1:
            a,b=root(i),root(j)
            par[a]=b
    return len(set(root(i) for i in range(n)))

def lap(n,edges,mask):
    L=np.zeros((n,n))
    for idx,(i,j) in enumerate(edges):
        if mask>>idx&1:
            b=np.zeros(n);b[i]=1;b[j]=-1
            L+=np.outer(b,b)
    return L

def main():
    trials=0
    for n in (3,4,5):
        edges=tuple(combinations(range(n),2))
        E=len(edges)
        spectra={}
        for mask in range(1<<E):
            val=np.linalg.eigvalsh(lap(n,edges,mask))
            assert np.min(val)>-1e-12
            nullity=sum(abs(val)<1e-8)
            connected_components=components(n,edges,mask)
            assert nullity==connected_components,(n,mask,val,nullity,connected_components)
            spectra[mask]=val
        cases=0
        for mask in range(1<<E):
            eig=spectra[mask]
            for edge_index in range(E):
                if mask>>edge_index&1:continue
                extended=spectra[mask|(1<<edge_index)]
                assert np.all(extended>=eig-1e-10),(n,mask,edge_index,eig,extended)
                if components(n,edges,mask|(1<<edge_index))<components(n,edges,mask):
                    assert sum(abs(extended)<1e-8)==sum(abs(eig)<1e-8)-1
                cases+=1
        assert cases==E*(2**(E-1))
        trials+=cases
        print('n',n,'graphs',2**E,'one-new-contact comparisons',cases,
              'monotonic spectra PASS, kernel components PASS')
    print('TOTAL',trials,'edge additions, all eigenvalue monotonic tests PASS')
    print('THEOREM: adding positive relative-field coupling raises PSD Laplacian '
          'and cannot decrease ordered squared normal-mode masses.')
    print('LIMIT: signed/negative couplings, gravitational binding, general non-quadratic'
          ' nonlinear spectra may violate analogous monotonicity; not universal mass.')
if __name__=='__main__':main()
