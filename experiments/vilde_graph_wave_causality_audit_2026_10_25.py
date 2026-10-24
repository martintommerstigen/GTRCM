#!/usr/bin/env python3
"""Graph-local continuous-time wave has no exact finite-distance light cone.
Compare synchronous neighbor updates. Standard algebra, not ontology/GR GEN.
Python stdlib only. Derived 2026-10-25 after Eira/Sigrid/Vera/Tuva audits.
"""
from decimal import Decimal, getcontext
from math import factorial
getcontext().prec=85
N=18
L=[[0]*N for _ in range(N)]
for i in range(N-1):
    L[i][i]+=1; L[i+1][i+1]+=1
    L[i][i+1]-=1; L[i+1][i]-=1
def multiply(vec):
    return [sum(L[i][j]*vec[j] for j in range(N)) for i in range(N)]
vectors=[[int(i==0) for i in range(N)]]
for _ in range(74): vectors.append(multiply(vectors[-1]))
t=Decimal("0.2")
print("distance | wave cos(t sqrt L) | wave/shortest-path term | heat exp(-t L)")
for d in range(1,9):
    assert all(vectors[k][d]==0 for k in range(d))
    assert vectors[d][d]==(-1)**d
    wave=sum((Decimal((-1)**k * v[d])*t**(2*k)/Decimal(factorial(2*k)) for k,v in enumerate(vectors)),Decimal(0))
    heat=sum((Decimal((-1)**k * v[d])*t**k/Decimal(factorial(k)) for k,v in enumerate(vectors)),Decimal(0))
    leading=t**(2*d)/Decimal(factorial(2*d))
    assert wave>0 and heat>0 and Decimal(".97")<wave/leading<Decimal("1.0001")
    print(d,str(wave),str(wave/leading),str(heat),sep=" | ")
# A synchronous neighbor rule has exact finite-step support.
v=[int(i==0) for i in range(N)]
for step in range(9):
    assert all(v[j]==0 for j in range(step+1,N))
    v=[(v[j-1] if j>0 else 0)+(v[j+1] if j<N-1 else 0) for j in range(N)]
print("PASS: continuous-time finite-vertex graph wave/heat have tails at every fixed distance;")
print("synchronous finite-step local updates have strict graph event cones.")
print("This says nothing about a physically generated local time or exact metric-graph/continuum wave cone.")
