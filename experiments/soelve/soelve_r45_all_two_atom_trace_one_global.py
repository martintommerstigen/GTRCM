#!/usr/bin/env python3
"""R45 exact complete 2-ATOM fixed local-trace-one minimum no-go.

CFS spin n=1, ambient H=C3. Admit ALL selfadjoint finite-rank
operators with at most 1 positive and 1 negative eigenvalue and
LOCAL trace=1, with two atom weights (lam,1-lam) and total volume=1,
boundedness T<=2. Unlike R44, neither local spectra nor support
subspaces are fixed (within this two-atom and constant-trace sector).

For each such x eigenvalues a,-b,0 with a-b=1, b>=0.
Self L(x,x)=(a²-b²)²/2=(1+2b)²/2>=1/2.
For any pair, spin1 CFS L(x,y)=(|lambda1|-|lambda2|)²/2>=0.
Therefore S>=.5*[lam²+(1-lam)²]>=1/4.
Equality requires lam=1/2, b_x=b_y=0, and L(x,y)=0.
Thus x,y must be positive rank1 projectors of trace1, and
for those L=0 iff the projectors are mutually orthogonal.
H=C3 admits P0=diag(1,0,0), P1=diag(0,1,0);
their T=1/2<2, S=1/4 and C(x,y)=0.

This is a GLOBAL variational theorem over all two-atom CFS
CONFIGURATIONS with BOTH local traces=1, not over measures with
three or more support atoms, unrestricted trace profiles, or
full CFS continuum. Its conclusion excludes nonzero temporal C
in this entire exact two-atom minimizer family.

R36's global pure rank1-sector arbitrary-support lower bound 1/6
remains lower than this two-support minimum, so adding support
may lower action further; do NOT conflate those two domains.
"""
import json
from pathlib import Path
import sympy as s
from soelve_r30_time_orientation import orientation
from soelve_r40_timelike_joint_variation import Lstar,action as R40_action
from soelve_r44_timelike_fixed_spectra_global_no_go import floor as R44_floor

def run(out='r45_all_trace_one_two_atom_cfs_global_min.json'):
 lam,bx,by,Lxy=s.symbols('lam bx by Lxy',real=True)
 S=lam**2*(1+2*bx)**2/2+(1-lam)**2*(1+2*by)**2/2+2*lam*(1-lam)*Lxy
 baseline=(lam**2+(1-lam)**2)/2
 # For all 0<=lam<=1, b>=0, Lxy>=0, S>=baseline>=1/4.
 assert s.simplify(baseline-s.Rational(1,4)-(lam-s.Rational(1,2))**2)==0
 assert s.simplify(S.subs({bx:0,by:0,Lxy:0})-baseline)==0
 P=s.diag(1,0,0);Q=s.diag(0,1,0)
 assert P*Q==s.zeros(3)
 assert s.trace(P)==s.trace(Q)==1
 assert P.rank()==Q.rank()==1
 # Direct spin n=1 actual eigenvalue/spectral-weight computation.
 def L(A,B):
  prod=A*B
  values=[]
  for root,m in prod.eigenvals().items():values.extend([root]*m)
  weights=[s.Abs(root) for root in values if root!=0][:2]
  weights=weights+[0]*(2-len(weights))
  return s.simplify(sum((v*v for v in weights),s.S.Zero)-s.Rational(1,2)*sum(weights,s.S.Zero)**2)
 assert L(P,P)==s.Rational(1,2)
 assert L(Q,Q)==s.Rational(1,2)
 assert L(P,Q)==0
 lam0=s.Rational(1,2)
 S0=lam0**2*L(P,P)+(1-lam0)**2*L(Q,Q)+2*lam0*(1-lam0)*L(P,Q)
 T0=lam0**2*1+(1-lam0)**2*1
 assert S0==s.Rational(1,4) and T0==s.Rational(1,2) and T0<2
 assert orientation(P,Q,P,Q)==0
 assert S0<R44_floor<R40_action(Lstar)
 # For all local-trace-one x with negative eigenvalue -b, b>0,
 # the self L is strictly >1/2; hence global equality forces
 # positive rank-one only. Orthogonality follows L(P,Q)=0.
 assert s.factor((1+2*bx)**2/2-s.Rational(1,2))==2*bx*(1+bx)
 data={
  "status":"R45 exact global two-atom constant-local-trace-one CFS theorem; all minima rank1 orthogonal and temporal C=0",
  "domain":"H=C3, spin n=1, two positive atoms, both operators selfadjoint with at most one positive/negative eigenvalue, each local trace=1, volume1, T<=2, unrestricted operator spectra and support directions",
  "universal_self_action_lower_bound":"L(x,x)=(1+2b_x)^2/2>=1/2 where x eigen=(1+b_x,-b_x,0), b_x>=0",
  "nonnegative_cross":"L(x,y)=1/2(|lambda1_xy|-|lambda2_xy|)^2>=0",
  "universal_full_measure_bound":"S>=1/2*(lambda^2+(1-lambda)^2)>=1/4",
  "equality_unique_weight":"1/2",
  "attaining_local_operators":"P0=diag(1,0,0), P1=diag(0,1,0), orthogonal rank-one positive projectors",
  "global_minimum_two_atom_action":"1/4",
  "attaining_boundedness_T":"1/2",
  "all_minimizers_have_spacelike_cross_L_zero":True,
  "all_minimizers_official_CFS_temporal_C_zero":True,
  "comparison":{"R40_weight_only":str(R40_action(Lstar)),
      "R44_fixed_spectra_all_orientations":str(R44_floor),
      "R45_all_two_atom_local_trace_one":"1/4",
      "R36_all_support_pure_rank1_C2":"1/6"},
  "critical_scope":"This is a strict theorem only for two-atom measures WITH both local traces=1. Does not extend automatically to three-plus atom CFS measures, more general trace-constrained variations or actual dynamics.",
  "not_claimed":["The universe selects orthogonal rank-one projector pairs.",
     "Full CFS minimizers are achronal or have no timelike links.",
     "The model contains a self-consistent physical observing agent.",
     "Born, relativistic gravity, or GTRCM universal microevent law has been derived."]
 }
 Path(out).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
 print('PASS R45: full trace-one 2-atom CFS minimum S=1/4, T=1/2.')
 print('PASS R45: all minimum configurations are orthogonal positive rank1, temporal C=0.')
 return data
if __name__=='__main__':run()
