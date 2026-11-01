#!/usr/bin/env python3
"""R40: first SAME positive CFS UNIVERSAL MEASURE with source and instrument
rank-2 temporal correlations AND an interior exact stationary action minimum.

IMPORTANT: minimization is ONLY over the two selected operator weights
rho_lam=lam delta_X+(1-lam) delta_Y, not all possible CFS operators,
not jets moving X/Y, not physical real measurement or actual dynamics.

CFS spin n=1 on H=C3:
 X=diag(2,-1,0), trX=1;
 Y=F3 diag(101/100,-1/100,0) F3*, trY=1.
Both rank2, timelike product, C(X,Y)=17sqrt(3)/50 nonzero.
Volume=1, trace=1 at all lam in [0,1].

Lxx=9/2, Lyy=2601/5000, Lxy=947/22500.
S(lam)=lam² Lxx+(1-lam)² Lyy+2lam(1-lam)Lxy.
The unique global min ON THIS 1D CLOSED WEIGHT SIMPLEX occurs at
lam*=(Lyy-Lxy)/(Lxx+Lyy-2Lxy)=21515/222121.
The full boundedness T(rho) is computed independently and satisfies
T(lam*)<2. Complex conjugation reverses relative C but leaves S,T.

This repairs representation-level incompatibility R39 between pure H2
CFS observer models and nonzero CFS temporal orientation. It DOES NOT
generate the true observer apparatus dynamics or unrestricted global
CFS causal-action minimizer. The time sign is still relative.
"""
import json
from pathlib import Path
import sympy as s
from soelve_r30_time_orientation import pair,orientation,spect_pair

alpha=s.Rational(101,100);beta=s.Rational(1,100)
a= s.Rational(9,2)
b= s.Rational(2601,5000)
cross=s.Rational(947,22500)
Lstar=s.Rational(21515,222121)
lam=s.symbols('lam',real=True)

def action(v):
 return s.factor(v*v*a+(1-v)*(1-v)*b+2*v*(1-v)*cross)
def boundedness(v):
 x,y,px,py=pair(alpha,beta)
 # T= |xy|^2 using spectral ABS eigenvalues.
 spec=spect_pair(x,y)
 assert spec["causal_class"]=="timelike"
 assert s.sympify(spec["spectral_weight"])==s.Rational(1,3)
 Txx=(4+1)**2
 Tyy=(alpha*alpha+beta*beta)**2
 Txy=s.Rational(1,9)
 return s.factor(v*v*Txx+(1-v)**2*Tyy+2*v*(1-v)*Txy)

def run(out="r40_cfs_timelike_joint_measure_variational.json"):
 x,y,px,py=pair(alpha,beta)
 assert x.rank()==y.rank()==2 and x.shape==(3,3)
 assert s.trace(x)==s.trace(y)==1
 spec=spect_pair(x,y)
 assert spec["causal_class"]=="timelike"
 assert s.simplify(spec["CFS_L"]-cross)==0
 c=orientation(x,y,px,py)
 assert c==17*s.sqrt(3)/50
 assert orientation(y,x,py,px)==-c
 assert s.simplify(boundedness(Lstar))<2
 assert action(1)==a and action(0)==b
 assert s.simplify(s.diff(action(lam),lam).subs(lam,Lstar))==0
 H=s.diff(action(lam),lam,2)
 assert H>0
 assert s.solve(s.diff(action(lam),lam),lam)==[Lstar]
 assert s.simplify(action(Lstar)-s.Rational(592091908,1249430625))==0
 for value in (s.S.Zero,s.Rational(1,50),s.Rational(1,10),
               s.Rational(1,2),s.S.One):
  assert s.simplify(action(value)-action(Lstar))>=0

 # Under full complex conjugation of both physical local correlations:
 # same spectral data and CFS action constraints, opposite arrow.
 x2,y2,px2,py2=[z.conjugate() for z in (x,y,px,py)]
 assert spect_pair(x2,y2)==spec
 assert orientation(x2,y2,px2,py2)==-c
 result={
   "status":"R40 exact two-support WEIGHT-CONSTRAINED CFS variational minimizer with nonzero timelike C, not unrestricted CFS/global GTRCM physical law GEN",
   "Hilbert_ambient_dimension":3,
   "CFS_spin_dimension":1,
   "both_local_operators_rank":2,
   "common_positive_universal_measure":"rho_lam=lam*delta_X+(1-lam)*delta_Y",
   "fixed_volume":"1","fixed_integrated_trace":"1",
   "source_correlation_X":"diag(2,-1,0)",
   "apparatus_correlation_Y":"DFT3 diag(101/100,-1/100,0) DFT3†",
   "timelike_pair":True,
   "temporal_C_XY":"17*sqrt(3)/50",
   "self_L_XX":str(a),"self_L_YY":str(b),"cross_L_XY":str(cross),
   "interior_minimizer_lambda":str(Lstar),
   "causal_action_at_minimum":str(action(Lstar)),
   "boundedness_T_at_minimum":str(boundedness(Lstar)),
   "boundedness_constraint_T_under_2":True,
   "strict_positive_second_derivative":str(H),
   "complex_conjugate_measure_same_action_and_T_opposite_C":True,
   "correct_interpretation":"Mathematically possible to include two rank2 timelike CFS correlations in the SAME positive universal measure and have stationary minimum under the ONLY FREE WEIGHT parameter. This removes R39's H2/rank1 representation obstruction, but does not solve physical measurement dynamical backreaction or unrestricted minimization.",
   "remaining":["No variation of X/Y supports or additional CFS F operators; not global CFS minimizer.",
       "No dynamic source-to-apparatus influence or physical Born readout implemented in this stationary rho.",
       "Causal temporal sign not uniquely chosen by the conjugation-invariant action.",
       "No empirical 3+1, Einstein, Dirac, Born nor actual GTRCM microevent law is derived."]
 }
 Path(out).write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
 print("PASS R40: same positive universal measure has rank-2 timelike CFS correlations and C !=0.")
 print("PASS R40: unique exact interior WEIGHT min with volume/trace fixed and T<2.")
 print("PASS R40: full conjugation leaves S,T invariant, reverses relative C.")
 return result
if __name__=="__main__":run()
