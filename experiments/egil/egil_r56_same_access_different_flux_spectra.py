#!/usr/bin/env python3
"""Egil R56: event-availability Γ does not determine a physical phase law.

Provenance: Martin GTRCM P1a 'something for something', Andreas AB5/AB6
endogenous comparisons, Eik R81 Z4 holonomy, Roger R54/R55 phase
provenance, Egil R51-R55. All prior work retains attribution.

In the CHOSEN simplified locally constrained binary exchange model from
Egil R55, a six-state connected access fragment (n=5) happens to have
six undirected allowed contact edges: cycle rank 6-6+1=1. Its connectivity
graph therefore permits a gauge-invariant U(1) comparison loop.
Two real Hermitian Hamiltonians have exactly the SAME allowed events:
    H0 (each allowed edge amplitude +g)
    Hpi (one loop edge -g; same local access).
They have identical second spectral moment Tr H²=12g², but
    Tr(H0^4)/g^4=52; Tr(Hpi^4)/g^4=36.
The loop phase alters spectral/multistep physical responses and cannot
be removed by local phase re-labelling. This is standard graph-gauge
physics and is NOT a derivation of nature's phases or Hamiltonian.

Negative control: on an acyclic path of four states (n=4), any sign
change to an edge can be gauge transformed away: Hbad = D H D,
so no new gauge-invariant loop response is created.

Exact SymPy integer algebra plus all 2^6 sign-frame transformations.
"""
import json
from itertools import product
import sympy as s

def neighbours(x):
    n=len(x)
    out=[]
    for i in range(n-1):
        if x[i]==x[i+1]:continue
        l=x[i-1] if i else 0
        r=x[i+2] if i+2<n else 0
        if l==r:
            z=list(x);z[i],z[i+1]=z[i+1],z[i]
            out.append(tuple(z))
    return tuple(out)

def connected_component(start):
    done={start}
    todo=[start]
    while todo:
        x=todo.pop()
        for y in neighbours(x):
            if y not in done:done.add(y);todo.append(y)
    return tuple(sorted(done))

def adjacency(vertices):
    at={x:i for i,x in enumerate(vertices)}
    n=len(vertices)
    A=s.zeros(n)
    for i,x in enumerate(vertices):
        for y in neighbours(x):
            assert y in at
            j=at[y]
            A[i,j]=1
    assert A==A.T
    return A,at

def path_tree_control():
    start=(1,0,0,0)
    V=connected_component(start)
    assert len(V)==4
    A,index=adjacency(V)
    assert sum(A)/2==3
    # One negative edge can always be absorbed into a vertex phase
    # on this tree; for this 4-state path select an endpoint edge.
    i=V.index((1,0,0,0))
    j=next(k for k in range(len(V)) if A[i,k]!=0)
    B=A.copy()
    B[i,j]=B[j,i]=-1
    D=s.eye(len(V))
    D[i,i]=-1
    assert D*A*D==B
    assert A.charpoly().as_expr()==B.charpoly().as_expr()
    assert s.trace(A**4)==s.trace(B**4)
    return {"n":4,"component":list(V),"vertex_count":len(V),
            "edges":3,"graph_cycle_rank":0,
            "one_negative_edge_gauge_equivalent":True,
            "fourth_moment":int(s.trace(A**4))}

def cyclic_comparator():
    start=(0,1,0,0,1)
    V=connected_component(start)
    A,index=adjacency(V)
    assert len(V)==6
    assert sum(A)/2==6
    assert s.trace(A*A)==12
    # Pick edge on the square (0,1,0,0,1)->(1,0,0,0,1).
    a=(0,1,0,0,1)
    b=(1,0,0,0,1)
    i,j=index[a],index[b]
    assert A[i,j]==1
    B=A.copy()
    B[i,j]=B[j,i]=-1
    assert s.trace(B*B)==12
    assert s.trace(A**4)==52
    assert s.trace(B**4)==36
    assert s.trace(A**6)==252
    assert s.trace(B**6)==108
    p0=s.factor(A.charpoly().as_expr())
    ppi=s.factor(B.charpoly().as_expr())
    assert s.factor(p0 - s.Symbol("lambda")**2*
             (s.Symbol("lambda")**2-1)*
             (s.Symbol("lambda")**2-5))==0
    assert s.factor(ppi - s.Symbol("lambda")**2*
             (s.Symbol("lambda")**2-3)**2)==0
    # Gauge transformations: arbitrary independent local sign choices.
    for signs in product((-1,1),repeat=6):
        D=s.diag(*signs)
        Ap=D*A*D
        Bp=D*B*D
        assert s.trace(Ap**4)==52
        assert s.trace(Bp**4)==36
        assert Ap.charpoly().as_expr()==A.charpoly().as_expr()
        assert Bp.charpoly().as_expr()==B.charpoly().as_expr()
    return {"n":5,"vertex_count":6,"edges":6,"cycle_rank":1,
        "states":list(V),
        "allowed_event_graph_equal_under_both_laws":True,
        "gauge_frames_tested":64,
        "H0_tr_H2":int(s.trace(A**2)),
        "Hpi_tr_H2":int(s.trace(B**2)),
        "H0_tr_H4":int(s.trace(A**4)),
        "Hpi_tr_H4":int(s.trace(B**4)),
        "H0_tr_H6":int(s.trace(A**6)),
        "Hpi_tr_H6":int(s.trace(B**6)),
        "H0_characteristic_polynomial":str(p0),
        "Hpi_characteristic_polynomial":str(ppi),
        "physical_dimensionless_difference":"Spectral response differs despite same kinetic accessibility. A coherent phase comparator is necessary to observe it."}

def main():
    print(json.dumps({"status":"PASS",
       "tree_negative_control":path_tree_control(),
       "cyclic_access_phase_witness":cyclic_comparator(),
       "interpretation":"A local access graph can generate dynamically disconnected fragments. But event availability and graph connectivity do not choose coherent phase/flux values; physically inequivalent laws share exactly the same Γ.",
       "not_claimed":"Actual atom Hamiltonians, measured spectrum of the Datla 2026 experiment, Born from P0/P1a, gravitation or GTRCM fundamental micro-law."},
       indent=2,ensure_ascii=False))

if __name__=="__main__":
    main()
