#!/usr/bin/env python3
"""Boundary-of-boundary=0 -> 1-form gauge covariance, not spin-2.
Tetrahedral 4-vertex/6-edge/4-face cochain complex. SymPy exact test.
"""
import sympy as s
verts=4
edges=[(0,1),(1,2),(2,0),(0,3),(1,3),(2,3)]
faces=[(0,1,2),(0,1,3),(0,2,3),(1,2,3)]
B=s.zeros(verts,len(edges))
for k,(i,j) in enumerate(edges):
    B[i,k]=-1; B[j,k]=1
F=s.zeros(len(edges),len(faces))
for k,(a,b,c) in enumerate(faces):
    for (u,v),sign in [((b,c),1),((a,c),-1),((a,b),1)]:
        for j,(p,q) in enumerate(edges):
            if (p,q)==(u,v):F[j,k]+=sign;break
            if (q,p)==(u,v):F[j,k]-=sign;break
        else:raise ValueError((u,v))
assert B*F==s.zeros(verts,len(faces))
assert B.rank()==3 and F.rank()==3
A=s.Matrix([2,-1,4,1,-3,6])
lam=s.Matrix([1,3,-2,4])
Aprime=A+B.T*lam
assert F.T*Aprime==F.T*A and Aprime!=A
for W in [s.eye(len(faces)),s.diag(1,2,3,4)]:
    K=F*W*F.T
    assert K*B.T==s.zeros(len(edges),verts)
    assert (Aprime.T*K*Aprime)[0]==(A.T*K*A)[0]
W=s.diag(1,2,3,4)
assert (A.T*F*F.T*A)[0]!=(A.T*F*W*F.T*A)[0]
print("PASS boundary-of-boundary=0, local gauge and face-flux invariant")
print("PASS different positive face weights yield different gauge-invariant actions")
print("NOT DERIVED: physical gauge dynamics, 3+1, graviton or quantum Born")
