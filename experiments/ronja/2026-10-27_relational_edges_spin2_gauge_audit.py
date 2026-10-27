#!/usr/bin/env python3
"""Ronja 2026-10-27. Exact conditional edge-to-tensor/spin2 audit.
REP/DER/DEM/NEG; NOT a GTRCM gravitational/quantum derivation.
Requires sympy and numpy."""
import sympy as S, numpy as np
eta=S.diag(-1,1,1,1)
pairs=[(i,j) for i in range(4) for j in range(i,4)]
def lengths(H):
 n=H.rows
 return [H[i,i] for i in range(n)]+[H[i,i]+H[j,j]-2*H[i,j] for i in range(n) for j in range(i+1,n)]
def from_lengths(L,n):
 H=S.diag(*L[:n]); k=n
 for i in range(n):
  for j in range(i+1,n):
   H[i,j]=H[j,i]=(L[i]+L[j]-L[k])/2; k+=1
 return H
def tt(n,H):
 n=np.asarray(n,float);n/=np.linalg.norm(n)
 P=np.eye(3)-np.outer(n,n)
 return P@H@P-P*np.trace(P@H)/2
def einstein(q,h):
 q=S.Matrix(q); qu=eta*q
 trace=(eta*h).trace();qh=h*qu
 ric=(q*qh.T+qh*q.T-(qu.T*q)[0]*h-q*q.T*trace)/2
 return S.simplify(ric-eta*(eta*ric).trace()/2)
def vec(H):return S.Matrix([H[i,j] for i,j in pairs])
def basis(z):
 i,j=pairs[z];H=S.zeros(4);H[i,j]=H[j,i]=1;return H
def matrixop(q,fn):
 return S.Matrix.hstack(*[vec(fn(q,basis(k))) for k in range(10)])
def main():
 H3=S.Matrix([[2,3,5],[3,7,11],[5,11,13]])
 H4=S.Matrix([[2,3,5,7],[3,11,13,17],[5,13,19,23],[7,17,23,29]])
 assert from_lengths(lengths(H3),3)==H3
 assert from_lengths(lengths(H4),4)==H4
 plus=S.diag(1,-1,0);cross=S.Matrix([[0,1,0],[1,0,0],[0,0,0]])
 assert lengths(cross)==[0,0,0,-2,0,0]
 assert lengths(plus)==[1,-1,0,0,1,-1]
 axes=[np.eye(3)[j] for j in range(3)]
 diag=[(axes[i]+axes[j])/np.sqrt(2) for i,j in ((0,1),(0,2),(1,2))]
 def rank(dirs,n):
  return np.linalg.matrix_rank(np.column_stack([tt(n,np.outer(d,d)).ravel() for d in dirs]),tol=1e-9)
 assert rank(axes,[0,0,1])==1
 rng=np.random.default_rng(27027)
 tests=[[0,0,1],[1,0,0],[0,1,0],[1,1,1]]+list(rng.normal(size=(1000,3)))
 assert all(rank(axes+diag,n)==2 for n in tests)
 q=S.Matrix([2,1,0,0]);xi=S.Matrix([1,-2,3,4])
 assert einstein(q,H4+q*xi.T+xi*q.T)==einstein(q,H4)
 assert (einstein(q,H4).T*eta*q)==S.zeros(4,1)
 assert matrixop(q,einstein).rank()==6
 qnull=S.Matrix([1,0,0,1])
 E=matrixop(qnull,einstein)
 G=S.Matrix.hstack(*[vec(qnull*x.T+x*qnull.T) for x in S.eye(4).columnspace()])
 assert E.rank()==4 and G.rank()==4 and E*G==S.zeros(10,4)
 hp=S.zeros(4);hp[1,1]=1;hp[2,2]=-1
 hx=S.zeros(4);hx[1,2]=hx[2,1]=1
 assert S.Matrix.hstack(G,vec(hp),vec(hx)).rank()==6
 assert einstein(qnull,hp)==einstein(qnull,hx)==S.zeros(4)
 def massive(q,h):return einstein(q,h)+2*(h-eta*(eta*h).trace())
 assert matrixop(q,massive).rank()==10
 assert massive(q,q*xi.T+xi*q.T)!=S.zeros(4)
 assert matrixop([0,S.sin(S.pi),0,0],einstein).rank()==0
 B=S.Matrix([[1,-1,0,0],[0,1,-1,0],[0,0,1,-1]])
 assert B.rank()==3 and len(B.nullspace())==1
 assert len(B[:2,:].nullspace())==2
 print("PASS six spatial edges reconstruct symmetric h_ij; ten 4-simplex intervals h_mu_nu")
 print("PASS full TT rank 2 across",len(tests),"directions; axis-only rank 1 along z")
 print("PASS 4D linearized Einstein gauge+Bianchi; nonnull rank6, null rank4 + 2 nongauge modes")
 print("PASS same interval data support distinct massive nongauge rank10 dynamics")
 print("PASS naive centered-difference Nyquist lattice zero mode")
 print("PASS Ward coupling graph connected -> 1 kappa; disconnected -> 2 kappas")
 print("NEG classical spin2 is gauge-consistent: tensor consistency DOES NOT entail Born")
if __name__=="__main__":main()
