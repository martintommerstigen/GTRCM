#!/usr/bin/env python3
"""R36: CFS rank-one COMPLEX qubit sector, observer included in universal measure.
Exact static variational calculation, NOT actual dynamics or measurement.
Known Bloch-sphere 2-design mathematics, not an original CFS theorem.

For Pu=(I+u.sigma)/2, L(Pu,Pv)=(1+u.v)^2/8.
For a probability measure on all pure complex qubit projectors:
 S=1/6+|m|²/4+||M-I/3||²/8 >= 1/6.
Here m=E[u], M=E[uu^T], tr(M)=1.
Previously R25 real-circle 3/16 was min ONLY in its restricted plane.

An actual-operator-designated 'apparatus' north-pole atom weight epsilon
can be included in universal measure with compensating source atoms
at south and three equal-azimuth ring points:
 t=(1/3-2eps)/(1-2eps); b=(1-4eps)/(4(1-3eps));
 c=3(1-2eps)^2/(4(1-3eps)); weights [eps,b,c/3,c/3,c/3].
For 0<eps<=1/4 this measure has m=0, M=I/3, S=1/6
and different source-witness comparison responses.
Beyond eps=1/4 no minimizer can include this much point mass:
 E[(1+3 u.z)^2]=4 >=16eps implies eps<=1/4.
A strict lower bound for eps>1/4 is S>=1/6+(4/9)(eps-1/4)^2.

The fixed apparatus operator, weight, universal measure, complex
Hilbert and Born-probe interpretation are REPRESENTATION assumptions.
No underlying CFS physical field equations or microevent law generated.
"""
import json
from pathlib import Path
import sympy as s
e=s.symbols('epsilon',real=True)
I=s.eye(3);N=s.Matrix([0,0,1]);SOUTH=-N
sigma=[s.Matrix([[0,1],[1,0]]),
       s.Matrix([[0,-s.I],[s.I,0]]),
       s.diag(1,-1)]

def plan(q):
 q=s.S(q)
 t=s.factor((s.Rational(1,3)-2*q)/(1-2*q))
 b=s.factor((1-4*q)/(4*(1-3*q)))
 c=s.factor(3*(1-2*q)**2/(4*(1-3*q)))
 r=s.sqrt(1-t*t)
 points=[N,SOUTH,s.Matrix([r,0,t]),
         s.Matrix([-r/2,s.sqrt(3)*r/2,t]),
         s.Matrix([-r/2,-s.sqrt(3)*r/2,t])]
 return points,[q,b,c/3,c/3,c/3],(t,b,c)
def moments(points,w):
 mass=s.factor(sum(w))
 m=s.simplify(sum((v*p for v,p in zip(w,points)),s.zeros(3,1)))
 M=s.simplify(sum((v*p*p.T for v,p in zip(w,points)),s.zeros(3)))
 return mass,m,M
def action(m,M):
 return s.factor((1+2*(m.T*m)[0]+s.trace(M*M))/8)
def projector(p):
 assert s.simplify((p.T*p)[0]-1)==0
 return s.simplify((s.eye(2)+sum(
      (p[j]*sigma[j] for j in range(3)),s.zeros(2)))/2)
def verify():
 points,w,pars=plan(e)
 mass,m,M=moments(points,w)
 assert s.simplify(mass-1)==0 and m==s.zeros(3,1)
 assert M==I/3
 assert action(m,M)==s.Rational(1,6)
 assert action(s.zeros(3,1),s.diag(s.Rational(1,2),s.Rational(1,2),0))==s.Rational(3,16)
 frozen_m=e*N
 frozen_M=(1-e)*I/3+e*N*N.T
 assert s.simplify(action(frozen_m,frozen_M)-(s.Rational(1,6)+e*e/3))==0
 # A 2-design has E[(1+3u.z)^2]=1+6m_z+9M_zz=4.
 # Any weight eps at u=north contributes 16eps => eps<=1/4.
 # If eps>1/4, D=16eps-4 and action surplus
 # >=m_z²/4+3(Mzz-1/3)²/16 >=D²/576.
 D,mm,dd,lam=s.symbols('D mm dd lam',real=True)
 f=mm*mm/4+3*dd*dd/16
 sol=s.solve((s.diff(f,mm)-6*lam,s.diff(f,dd)-9*lam,
              6*mm+9*dd-D),(mm,dd,lam),dict=True)
 assert len(sol)==1 and s.simplify(f.subs(sol[0])-D*D/576)==0
 return {"full_complex_projector_sector_global_minimum":"1/6",
         "older_real_plane_minimum":"3/16",
         "frozen_source_plus_apparatus_action":"1/6+epsilon²/3",
         "optimized_joint_source_apparatus_action":"1/6 for 0<=epsilon<=1/4",
         "maximal_north_apparatus_mass":"1/4",
         "lower_bound_for_epsilon_above_1_over_4":"1/6+(4/9)(epsilon-1/4)^2",
         "ring_latitude":str(pars[0]),
         "south_source_mass":str(pars[1]),
         "total_three_ring_source_mass":str(pars[2])}

def samples():
 rows=[]
 for q in (s.S.Zero,s.Rational(1,16),s.Rational(1,6),
           s.Rational(1,5),s.Rational(1,4)):
  pts,w,pars=plan(q)
  mass,m,M=moments(pts,w)
  assert mass==1 and m==s.zeros(3,1) and M==I/3
  assert all(s.simplify(v)>=0 for v in w)
  assert action(m,M)==s.Rational(1,6)
  response=s.factor((1-2*q)/(2*(1-q)))
  direct=s.simplify(sum(
    w[i]*(1+(pts[i].T*N)[0])/2 for i in range(1,5))/(1-q))
  assert direct==response
  if q==s.Rational(1,6):
   # Verify actual COMPLEX 2x2 projector operator kernels, all 25 pairs.
   Ps=[projector(p) for p in pts]
   for i in range(5):
    for j in range(5):
     v=s.simplify(s.trace(Ps[i]*Ps[j]))
     assert s.simplify(v-(1+(pts[i].T*pts[j])[0])/2)==0
     assert s.simplify(v*v/2-(1+(pts[i].T*pts[j])[0])**2/8)==0
  rows.append({"apparatus_mass":str(q),
      "universal_action":"1/6","boundedness_T":"1/3",
      "volume":"1","mean_operator_trace":"1",
      "mean_source_only_overlap_with_apparatus":str(response),
      "south_mass":str(w[1]),
      "ring_each_mass":str(w[2]),
      "ring_latitude":str(pars[0]),
      "source_apparatus_operators_distinct":bool(q>0)})
 assert rows[0]["mean_source_only_overlap_with_apparatus"]=="1/2"
 assert rows[2]["mean_source_only_overlap_with_apparatus"]=="2/5"
 assert rows[-1]["mean_source_only_overlap_with_apparatus"]=="1/3"
 return rows

def run(out="r36_cfs_observer_measure_capacity.json"):
 data={"status":"R36 exact DER/NEG, observer-as-fixed-atom in restricted CFS rank-one positive C² variational measure; no quantum instrument dynamics or GTRCM GEN",
   "published_math":"CFS causal action in spin1 rank-one projectors, qubit Bloch sphere and spherical 2-designs",
   "identity":"S=1/6+|E[u]|²/4+||E[uu^T]-I3/3||_F²/8",
   "proof":verify(),"exact_cases":samples(),
   "essential_caveat":"The designation 'apparatus' and its north-pole atom weight are imposed in the representation. Joint minimization permits source variation, but does NOT generate time evolution, Born, instrument preparation, field equations or the actual physical microevent.",
   "strong_new_boundary":"A normalized fixed single-projector apparatus contribution of epsilon>1/4 is incompatible with any global minimizing two-design measure in this CFS projector sector. For <=1/4 the source can change while the whole action remains minimal."}
 Path(out).write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
 print("PASS R36: CFS complex qubit global minimum 1/6; old real-circle 3/16 superseded.")
 print("PASS R36: joint source+apparatus minimizers exist explicitly up to epsilon=1/4.")
 print("PASS R36: strict above-capacity penalty; 25 complex projector kernel controls.")
 return data
if __name__=="__main__":run()
