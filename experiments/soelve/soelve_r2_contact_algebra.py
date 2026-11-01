#!/usr/bin/env python3
"""R2: Recover collective contact from compositions of *local* reciprocal events.

Four response channels, three reversible 2-contact actions each.
The triangle + isolated channel and the three-spoke star look identical
to every tested PAIRWISE "do the events interfere?" interrogation.
But the cyclic THIRD-order operational response and the Lie closure differ.
All matrix arithmetic and ranks are exact Fractions, no numpy needed.
Mathematical graphs/rotations/probe access are REP assumptions, not GTRCM GEN.
"""
from __future__ import annotations
from fractions import Fraction as F
from itertools import combinations
from pathlib import Path
import json

N=4
Z=F(0); O=F(1)
I=tuple(tuple(F(i==j) for j in range(N)) for i in range(N))
TRIANGLE=((0,1),(1,2),(0,2))
STAR=((0,1),(0,2),(0,3))
C=F(15,17); S=F(8,17)

def matmul(a,b):
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(N)),Z)
                  for j in range(N)) for i in range(N))
def transpose(a):
    return tuple(tuple(a[j][i] for j in range(N)) for i in range(N))
def matadd(a,b):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(N)) for i in range(N))
def matsub(a,b):
    return tuple(tuple(a[i][j]-b[i][j] for j in range(N)) for i in range(N))
def trace(a):
    return sum((a[i][i] for i in range(N)),Z)
def skew(i,j):
    r=[[Z for _ in range(N)] for _ in range(N)]
    r[i][j]=-O; r[j][i]=O
    return tuple(tuple(row) for row in r)
def gate(i,j):
    r=[list(x) for x in I]
    r[i][i]=C;r[j][j]=C;r[i][j]=-S;r[j][i]=S
    a=tuple(tuple(row) for row in r)
    assert matmul(transpose(a),a)==I
    return a
def bracket(a,b):
    return matsub(matmul(a,b),matmul(b,a))
def vec_skew(a):
    assert a==tuple(tuple(-a[j][i] for j in range(N)) for i in range(N))
    return tuple(a[i][j] for i in range(N) for j in range(i+1,N))
def rank(vectors):
    bas={}
    for vec in vectors:
        w=[F(x) for x in vec]
        for p,v in sorted(bas.items()):
            if w[p]:
                factor=w[p]
                w=[x-factor*y for x,y in zip(w,v)]
        if any(w):
            p=next(j for j,x in enumerate(w) if x)
            factor=w[p]
            bas[p]=tuple(x/factor for x in w)
            # RREF not necessary; reduce later vectors in ascending pivots.
            bas=dict(sorted(bas.items()))
    return len(bas)
def closure(gens):
    basis=list(gens)
    seen={vec_skew(g) for g in basis}
    while True:
        new=[]
        for a in basis:
            for b in basis:
                x=bracket(a,b)
                v=vec_skew(x)
                if v not in seen and rank([vec_skew(y) for y in basis+new+[x]])>len(basis)+len(new):
                    new.append(x);seen.add(v)
        if not new:break
        basis+=new
        assert len(basis)<=N*(N-1)//2
    return len(basis),basis

def fixed_linear_dim(basis):
    # Each J v=0. Stack rows and calculate matrix rank over the rationals.
    rows=[tuple(g[i][j] for j in range(N)) for g in basis for i in range(N)]
    return N-rank(rows)

def inspect(name,edges):
    operators=[gate(*e) for e in edges]
    generators=[skew(*e) for e in edges]
    interactions=[matmul(a,b)!=matmul(b,a) for a,b in combinations(operators,2)]
    assert interactions==[True,True,True]
    single_traces=[str(trace(u)) for u in operators]
    pair_traces=[str(trace(matmul(a,b))) for a,b in combinations(operators,2)]
    # This is operationally represented by forward/reverse probes: K=U-U^T.
    K=[matsub(u,transpose(u)) for u in operators]
    t=trace(matmul(matmul(K[0],K[1]),K[2]))
    closure_dim,span=closure(generators)
    return {
       "name":name,
       "event_contacts_count":len(edges),
       "pairwise_noncommutation":interactions,
       "single_response_traces":single_traces,
       "two_event_response_traces":pair_traces,
       "third_order_forward_reverse_trace":str(t),
       "third_order_trace_nonzero":bool(t),
       "generated_local_response_algebra_dim":closure_dim,
       "linear_response_fixed_directions":fixed_linear_dim(span),
       "assumed_edges_for_model_only":[list(e) for e in edges]
    }

def run(out="r2_operational_contact_results.json"):
    a=inspect("triangle + isolated channel",TRIANGLE)
    b=inspect("three-spoke star",STAR)
    for k in ("event_contacts_count","pairwise_noncommutation",
              "single_response_traces","two_event_response_traces"):
        assert a[k]==b[k],(k,a[k],b[k])
    assert a["third_order_trace_nonzero"] and not b["third_order_trace_nonzero"]
    assert (a["generated_local_response_algebra_dim"],
            b["generated_local_response_algebra_dim"])==(3,6)
    assert (a["linear_response_fixed_directions"],
            b["linear_response_fixed_directions"])==(1,0)
    # Direct exact trace: each K=(16/17) A, triangle product trace=+1.
    assert a["third_order_forward_reverse_trace"]==str((F(16,17))**3)
    assert b["third_order_forward_reverse_trace"]=="0"
    result={"status":"REP/DER/NEG: 3-event reconstruction from consequences, not physical law GEN",
      "triangle":a,"star":b,
      "theorem":"Pairwise event commutation and one/two-event trace data cannot reconstruct all physical contact participation. An accessible triple ordered forward/reverse response distinguishes triangle from star.",
      "warning":"The trace of full response transformations requires physically available preparation/readout. Graph and 4-vector response were assumed; operation labels are physical events, not primitive site identities. Lie closure forgets detailed event cost."}
    Path(out).write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n")
    print("PASS: pairwise interference, single- and pair-traces identical")
    print("PASS: triple forward/reverse trace triangle",a["third_order_forward_reverse_trace"],"star 0")
    print("PASS: observable Lie closure dimensions 3 vs 6, fixed directions 1 vs 0")
    return result

if __name__=="__main__":run()
