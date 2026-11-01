#!/usr/bin/env python3
"""R3: reconstruct closed contact loops from ordered physically reversible events.
The graph is hidden from the *invariant* (but selected in experiment creation).
For distinct consecutively ordered contacts: signed response trace detects a
simple closed loop, but an open chain has zero trace. Rational exact checks.
These traces are NOT Maxwell holonomy or proof of emergent space-time.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import json

def identity(n):
    return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def mul(A,B):
    n=len(A)
    return tuple(tuple(sum((A[i][k]*B[k][j] for k in range(n)),F(0))
                      for j in range(n)) for i in range(n))
def trans(A):
    return tuple(tuple(A[j][i] for j in range(len(A))) for i in range(len(A)))
def minus(A,B):
    return tuple(tuple(A[i][j]-B[i][j] for j in range(len(A))) for i in range(len(A)))
def trace(A):
    return sum((A[i][i] for i in range(len(A))),F(0))
def gate(n,edge,q):
    a,b=edge
    assert a!=b
    t=F(q)
    cosine=(1-t*t/4)/(1+t*t/4)
    sine=t/(1+t*t/4)
    A=[list(row) for row in identity(n)]
    A[a][a]=A[b][b]=cosine
    A[a][b]=-sine
    A[b][a]=sine
    U=tuple(tuple(row) for row in A)
    assert mul(trans(U),U)==identity(n)
    return U,2*sine

def response_trace(n,edges,q):
    M=identity(n)
    product=F(1)
    for edge in edges:
        U,amount=gate(n,edge,q)
        M=mul(M,minus(U,trans(U)))
        product*=amount
    return trace(M),product

def run(out="r3_causal_contact_loops.json"):
    cases=[]
    for m in range(3,10):
        cycle=tuple((i,i+1) for i in range(m-1))+((0,m-1),)
        path=tuple((i,i+1) for i in range(m))
        for q in (F(1,3),F(1,2),F(1)):
            loop,expected=response_trace(m,cycle,q)
            open_path,_=response_trace(m+1,path,q)
            assert loop==((-1)**(m+1))*expected and loop!=0
            assert open_path==0
            cases.append({"events":m,"strength":str(q),"cycle_trace":str(loop),
                          "path_trace":str(open_path),
                          "closed_loop_witness":True})
    assert len(cases)==21
    result={"status":"REP / exact DER / NEG; simultaneous reciprocal edge actions preselected",
            "tested":len(cases),
            "cycle_lengths":list(range(3,10)),
            "couplings":["1/3","1/2","1"],
            "law":"For edges (0,1),(1,2),...,(m-2,m-1),(0,m-1), tr prod_j(U_j-U_j^-1)=(-1)^(m+1) prod_j(2 sin theta_j); an open simple path has zero trace. Sign depends on contact orientations.",
            "cases":cases,
            "caveats":["A trace is not an externally privileged physical observer; it is a global comparative response requiring real operational access",
                       "Only these chosen closed/open event sequence geometries are classified, not arbitrary event networks",
                       "No fundamental graph, metric, scale, local time, gauge field, quantum Born, or Einstein action generated."]}
    Path(out).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS: 21 exact simple-loop versus open-chain contrasts; lengths 3..9.")
    print("PASS: three independent contact strengths; every closed-loop trace nonzero.")
    print("PASS: finite local event matrices are strictly norm-preserving.")
    return result
if __name__=="__main__":run()
