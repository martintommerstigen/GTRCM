#!/usr/bin/env python3
"""Roger R21 — conditional classical diffusion from Eik F squared.

The underlying local reversible Eik F is NOT replaced by a new primitive.
Two physical successive F events equal a vertex swap while the mediator
returns. If and only if these double contacts occur as compound events
at selected rates w_ij, exact symmetric-exclusion diffusion follows.

Exact one-point closure, conservation, spectral decay, finite-speed no-go.
All graph/transition calculations with SymPy rational arithmetic.
"""
from itertools import combinations
from fractions import Fraction
from collections import defaultdict
from math import comb, factorial
import sympy as sp
import json

def swaps(x,i,j):
    if ((x>>i)^(x>>j))&1:x^=(1<<i)|(1<<j)
    return x

def graph_laplacian(V,edges,weights):
    L=sp.zeros(V)
    for (i,j),w in zip(edges,weights):
        L[i,i]+=w;L[j,j]+=w;L[i,j]-=w;L[j,i]-=w
    return L

def audit(V,edges,heavy=False):
    weights=tuple(sp.Rational(1+(k%3),2) for k in range(len(edges)))
    L=graph_laplacian(V,edges,weights)
    assert L==L.T and L*sp.ones(V,1)==sp.zeros(V,1)
    for s in range(1<<V):
        occ=sp.Matrix([(s>>i)&1 for i in range(V)])
        actual=sp.zeros(V,1)
        for (i,j),w in zip(edges,weights):
            flipped=swaps(s,i,j)
            occ_next=sp.Matrix([(flipped>>i2)&1 for i2 in range(V)])
            actual+=w*(occ_next-occ)
        assert actual==-L*occ
        assert sum(actual)==0
    # Expected-value equation holds for any joint probability distribution
    # because the generator identity holds pointwise, with no independence.
    return len(edges),1<<V

def path_first_signal(n):
    V=n+1
    edges=[(i,i+1) for i in range(n)]
    L=graph_laplacian(V,edges,[sp.Rational(1)]*n)
    Q=-L
    for power in range(n):
        assert (Q**power)[0,n]==0
    assert (Q**n)[0,n]==1
    return {"hops":n,"first_nonzero_Taylor_order":n,
      "coefficient":str(sp.Rational(1,factorial(n))),
      "any_positive_t":"strictly positive from irreducible CTMC, no finite lightcone"}

def main():
    cnt=0;states=0
    for V in range(1,6):
        e_all=list(combinations(range(V),2))
        for mask in range(1<<len(e_all)):
            edges=tuple(e for k,e in enumerate(e_all) if (mask>>k)&1)
            _,n=audit(V,edges)
            cnt+=1;states+=n
    assert cnt==1099 and states==33866
    cycle5=tuple((i,(i+1)%5) for i in range(5))
    eig=sorted((sp.simplify(x) for x in
       graph_laplacian(5,cycle5,[sp.Integer(1)]*5).eigenvals().keys()),key=float)
    assert eig==[0,(5-sp.sqrt(5))/2,(5+sp.sqrt(5))/2]
    assert all(graph_laplacian(5,cycle5,[sp.Integer(1)]*5).eigenvals()[e]==
               (1 if e==0 else 2) for e in eig)
    paths=[path_first_signal(n) for n in range(1,8)]
    assert [p["coefficient"] for p in paths]==[
        str(sp.Rational(1,factorial(n))) for n in range(1,8)]
    result={
      "status":"REP/DER/DEM/NEG, not actual GR or physical GEN",
      "all_labeled_simple_graphs_V_le_5":cnt,
      "all_source_states_pointwise_checked":states,
      "assumed_compound_event":"two sequential Eik F at one edge => node exchange and mediator unchanged",
      "assumed_generator":"(L f)(a)=sum_edges w_e[f(swap_e(a))-f(a)]",
      "exact_one_point_law":"d E[a_i]/dt = sum_{j adjacent i} w_ij(E[a_j]-E[a_i])",
      "needs_no_molecular_chaos":True,
      "conserved_sum_N":True,
      "cycle5_laplacian_eigenvalues":[str(x) for x in eig],
      "path_propagation_order":paths,
      "strict_finite_signal_speed":False,
      "limitation":"The compound-event Poisson scheduler and edge weights were assumed. Local contacts alone do not generate a Lorentz light cone."
    }
    print(json.dumps(result,indent=2,ensure_ascii=False))
    print("R21 EXACT EXCLUSION-DIFFUSION CHECKS PASS")
if __name__=="__main__":main()
