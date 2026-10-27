#!/usr/bin/env python3
"""Inger Lise 2026-10-27: exact rank-2 mobility/Ward/Green audit.
Source-first GTRCM conditional countermodel. Not empirical physics or GEN.
Requires sympy and numpy. A longer separately run file is in conversation.
"""
import sympy as S
import numpy as np
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

def audit(nx,ny):
    sites=[(x,y) for x in range(nx) for y in range(ny)]
    ix={p:i for i,p in enumerate(sites)}
    events=[];tags=[]
    def column(terms,tag):
        v=S.zeros(len(sites),1)
        for xy,k in terms:v[ix[xy]]+=k
        events.append(v);tags.append(tag)
    for x in range(nx-2):
        for y in range(ny):
            column([((x,y),1),((x+1,y),-2),((x+2,y),1)],("xx",x,y))
    for x in range(nx):
        for y in range(ny-2):
            column([((x,y),1),((x,y+1),-2),((x,y+2),1)],("yy",x,y))
    for x in range(nx-1):
        for y in range(ny-1):
            column([((x,y),1),((x+1,y),-1),((x,y+1),-1),((x+1,y+1),1)],("xy",x,y))
    E=S.Matrix.hstack(*events)
    C=S.Matrix([[1]*len(sites),[x for x,y in sites],[y for x,y in sites]])
    assert C*E==S.zeros(3,E.cols) and E.rank()==nx*ny-3
    return E,C,ix,tags

for nx in range(2,8):
    for ny in range(2,8):audit(nx,ny)
E,C,ix,tags=audit(4,4)
def e(p):
    v=S.zeros(16,1);v[ix[p]]=1;return v
h=e((1,0))-e((0,0));v=e((0,1))-e((0,0))
assert [E.rank(),E.row_join(h).rank(),E.row_join(h).row_join(v).rank()]==[13,14,15]
assert C*h==S.Matrix([0,1,0]) and C*v==S.Matrix([0,0,1])
old=e((1,1))-e((2,1));new=e((1,2))-e((2,2))
assert new-old==-E[:,tags.index(("xy",1,1))]
for a,b in ((2,2),(3,3),(4,4),(3,5)):
    EE,_,_,_=audit(a,b)
    D=smith_normal_form(EE,domain=ZZ)
    assert all(abs(D[i,i])==1 for i in range(a*b-3))
print("PASS 36 rectangular networks, conserved Q/Px/Py, rank N-3")
print("PASS 4x4 restricted mobility and mobile dipole; added independent steps: 13 -> 14 -> 15")
print("PASS no integer torsion in four Smith-normal-form instances")

p=S.Matrix([1,2,0,0]);xi=S.Matrix([0,0,1,0])
H=S.Matrix(4,4,lambda i,j:i+j+(i==j))
def W(A):return A*p-p*S.trace(A)
assert W(H+p*p.T)==W(H)
assert W(H+p*xi.T+xi*p.T)-W(H)==S.Matrix([0,0,5,0])
T=S.diag(4,-1,0,0)
assert (p.T*T*p)[0]==0 and T*p==S.Matrix([4,-2,0,0])
gens=[]
for i in range(4):
    z=S.eye(4)[:,i];gens.append(p*z.T+z*p.T)
pairs=[(i,j) for i in range(4) for j in range(i,4)]
rank_full=S.Matrix([[G[i,j] for G in gens] for i,j in pairs]).rank()
assert rank_full==4
print("PASS scalar Hessian-gauge rank 1 < full diffeo rank 4")
print("PASS source Ward pTp=0 but pT nonzero; stress conservation not forced")

for k in ((.1,.3,1.0),(.2,.9,-.4),(1.1,.1,.3)):
    z=[np.exp(1j*x)-1 for x in k]
    ell=sum(abs(t)**2 for t in z)
    assert abs(sum(abs(a*b)**2 for a in z for b in z)-ell**2)<1e-13
lam=lambda n:4*np.sin(np.pi*n/128)**2
ratio=(lam(2)/lam(1))**2
assert 15.9<ratio<16 and 3.9<lam(2)/lam(1)<4
r=S.symbols("r",positive=True)
rad=lambda f:S.simplify(S.diff(f,r,2)+2*S.diff(f,r)/r)
assert rad(-r/(8*S.pi))==-1/(4*S.pi*r)
print("PASS rank2 static 1/k^4 vs Poisson 1/k^2; 3D free Green grows ~r")
print("NEG: rank2 local gauge alone does not select GR or universal free fall")
