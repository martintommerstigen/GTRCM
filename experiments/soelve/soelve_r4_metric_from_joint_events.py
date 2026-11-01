#!/usr/bin/env python3
"""R4: infer a common complex-Lorentz quadratic form from FOUR observed local
event response transformations, WITHOUT providing a metric to the solver.

The generator library contains a chosen real 8-vector representation of
four COMPLEX response channels (t,x,y,z), which is a REP assumption.
Exact rational null-space of the event-invariant symmetric forms.
No physical derivation of dimensions, Einstein equations or Born rule.
"""
from __future__ import annotations
from fractions import Fraction as F
from pathlib import Path
import json

N=8; Z=F(0); O=F(1)
PAIR=[(i,j) for i in range(N) for j in range(i,N)]
E=tuple(tuple(F(i==j) for j in range(N)) for i in range(N))
EXPECTED=tuple(tuple((O if i==j and i<2 else -O if i==j else Z)
                     for j in range(N)) for i in range(N))

def mm(a,b):
    return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(N)),Z)
                       for j in range(N)) for i in range(N))
def mt(a):
    return tuple(tuple(a[j][i] for j in range(N)) for i in range(N))
def ma(a,b):
    return tuple(tuple(a[i][j]+b[i][j] for j in range(N)) for i in range(N))
def ms(a,b):
    return tuple(tuple(a[i][j]-b[i][j] for j in range(N)) for i in range(N))
def sc(a,r):
    return tuple(tuple(r*a[i][j] for j in range(N)) for i in range(N))
def inv(a):
    rows=[list(a[i])+list(E[i]) for i in range(N)]
    for k in range(N):
        pivot=next(j for j in range(k,N) if rows[j][k])
        rows[k],rows[pivot]=rows[pivot],rows[k]
        r=rows[k][k]; rows[k]=[v/r for v in rows[k]]
        for i in range(N):
            if i==k:continue
            q=rows[i][k]
            if q:rows[i]=[x-q*y for x,y in zip(rows[i],rows[k])]
    return tuple(tuple(row[N:]) for row in rows)
def event_matrix(name):
    m=[[Z for _ in range(N)] for _ in range(N)]
    if name=="phase":
        for i in (0,2,4,6):
            m[i][i+1]=-O; m[i+1][i]=O
    elif name.startswith("boost_"):
        k={"boost_x":2,"boost_y":4,"boost_z":6}[name]
        for a,b in ((0,k),(1,k+1)):
            m[a][b]=O; m[b][a]=O
    else:
        pair={"rot_xy":(2,4),"rot_yz":(4,6),"rot_xz":(2,6)}[name]
        for a,b in ((pair[0],pair[1]),(pair[0]+1,pair[1]+1)):
            m[a][b]=-O;m[b][a]=O
    return tuple(tuple(row) for row in m)
def finite_response(name):
    J=sc(event_matrix(name),F(1,2))
    return mm(inv(ms(E,sc(J,F(1,2)))),ma(E,sc(J,F(1,2))))
def recover_generator(C):
    # Reconstruct infinitesimal response from observed finite event matrix.
    return sc(mm(ms(C,E),inv(ma(C,E))),F(2))
def basis_symmetric(k):
    p,q=PAIR[k]
    r=[[Z for _ in range(N)] for _ in range(N)]
    r[p][q]=O;r[q][p]=O
    return tuple(tuple(row) for row in r)
def constraints(generators):
    # Derived from observed response C via inverse Cayley. Invariance:
    # J^T B + B J=0. B itself is never supplied to the linear solver.
    bases=[basis_symmetric(k) for k in range(len(PAIR))]
    rows=[]
    for g in generators:
        for i,j in PAIR:
            row=[]
            for b in bases:
                a=ma(mm(mt(g),b),mm(b,g))
                row.append(a[i][j])
            rows.append(row)
    return rows
def nullspace(rows,n):
    # Exact reduced row echelon elimination with rational entries.
    piv={}
    for src in rows:
        w=[F(v) for v in src]
        for k,v in sorted(piv.items()):
            if w[k]:
                t=w[k]
                w=[a-t*b for a,b in zip(w,v)]
        if not any(w):continue
        k=next(i for i,v in enumerate(w) if v)
        p=w[k];w=[v/p for v in w]
        for old,vec in list(piv.items()):
            if vec[k]:
                t=vec[k];piv[old]=[a-t*b for a,b in zip(vec,w)]
        piv[k]=w
    free=[i for i in range(n) if i not in piv]
    basis=[]
    for f in free:
        b=[Z for _ in range(n)];b[f]=O
        for k,v in piv.items():b[k]=-v[f]
        assert all(sum((a*x for a,x in zip(row,b)),Z)==0 for row in rows)
        basis.append(b)
    return len(piv),basis
def unpack(vec):
    A=[[Z for _ in range(N)] for _ in range(N)]
    for (i,j),v in zip(PAIR,vec):
        A[i][j]=v; A[j][i]=v
    return tuple(tuple(row) for row in A)
def qform_invariant(C,B):
    return mm(mm(mt(C),B),C)==B

def fit(names):
    observed=[finite_response(name) for name in names]
    J=[recover_generator(C) for C in observed]
    assert all(J[i]==sc(event_matrix(names[i]),F(1,2))
               for i in range(len(names)))
    rank,basis=nullspace(constraints(J),len(PAIR))
    return rank,[unpack(v) for v in basis]

def run(out="r4_metric_from_consequences.json"):
    selected=["phase","boost_x","rot_xy","rot_yz"]
    rank,forms=fit(selected)
    assert rank==35 and len(forms)==1,(rank,len(forms))
    learned=forms[0]
    assert learned[0][0]!=0
    learned=sc(learned,O/learned[0][0])
    assert learned==EXPECTED,learned

    # Independent events not used in the reconstruction:
    holdouts=["boost_y","boost_z","rot_xz"]
    assert all(qform_invariant(finite_response(n),learned) for n in holdouts)

    phase_rank,phase_forms=fit(["phase"])
    lorentz_rank,lorentz_forms=fit(["boost_x","rot_xy","rot_yz"])
    assert len(phase_forms)==16,(phase_rank,len(phase_forms))
    assert len(lorentz_forms)==3,(lorentz_rank,len(lorentz_forms))

    # With phase only, indefinite geometry is NOT uniquely identified.
    # With Lorentz only, the two real quadrature copies can be coupled.
    broken=[list(row) for row in learned]
    broken[2][2]=F(-2);broken[3][3]=F(-2)
    broken=tuple(tuple(row) for row in broken)
    assert not qform_invariant(finite_response("boost_x"),broken)

    summary={"status":"exact REP/DER; Lorentz generator repertoire and 4 complex channels imported",
             "fitted_physical_event_types":selected,
             "inferred_symmetric_bilinear_constraints_rank":rank,
             "candidate_symmetric_forms_dimension":len(forms),
             "inferred_B_diagonal":[str(learned[i][i]) for i in range(N)],
             "signature_real":[2,6],
             "effective_complex_signature":[1,3],
             "phase_only":len(phase_forms),
             "lorentz_events_without_phase":len(lorentz_forms),
             "heldout_event_types":holdouts,
             "all_heldout_preserve_inferred_B":True,
             "unequal_spatial_coefficient_falsified_by_boost":True,
             "caveat":"This is operational metric reconstruction in a CHOSEN complex 4-vector representation, NOT generation of actual 3+1 spacetime, Born, spin-2 Einstein gravitation or a physical event-selection mechanism."}
    Path(out).write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n")
    print("PASS: 4 joint event types infer unique symmetric B up to scale (rank 35/36).")
    print("PASS: real signature (2,6), complex Lorentz signature (1,3).")
    print("PASS: phase-only 16 forms; Lorentz-only 3; joint exactly 1.")
    print("PASS: 3 unfit event types preserve recovered geometry.")
    return summary

if __name__=="__main__":run()
