#!/usr/bin/env python3
"""R39 CFS temporal orientation REPRESENTATION no-go and bridge correction.

Official CFS C(x,y)=i Tr(yx Py Px - xy Px Py), where Px,Py
are orthogonal range projections.

THEOREM 1 (any Hilbert dimension): If x is rank one, x=alpha P,
Px=P, then by trace cyclicity
 Tr(yx Py Px)=alpha Tr(y P Py P)
             =alpha Tr(P y P Py)=Tr(x y Px Py).
Thus C=0 for ANY y. Same if y rank one (antisymmetry).

THEOREM 2 (H=C2): A 2x2 selfadjoint x,y is rank 0,1 or 2.
If either rank <=1, theorem 1 applies; if both rank 2,
Px=Py=I2 and C=i Tr([y,x])=0. Thus C IDENTICALLY ZERO
for all CFS operator configurations in ambient H=C2.

Nonzero CFS orientation requires dim H>=3 AND BOTH participating
correlation operators rank>=2 (necessary, not sufficient).
Exact counterconstruction: R30 H=C3 x,y rank2 has
C=101 sqrt(3)/3 and timelike causal spectrum.

THEREFORE the R36-R38 positive qubit rank-one CFS universal-measure
minimizers cannot contain an actual intrinsic temporal CFS orientation.
They are valid STATIC observer-in-measure toy models, but may NOT be
claimed to have joined R30-R33 time-orientation dynamics yet.
"""
import json
from pathlib import Path
import sympy as s
from soelve_r30_time_orientation import pair,orientation,spect_pair
from soelve_r36_cfs_observer_in_measure import projector,plan

def check():
 x,y,px,py=pair(s.Integer(100),s.Integer(1))
 c=orientation(x,y,px,py)
 assert c==s.Rational(101,3)*s.sqrt(3)
 assert spect_pair(x,y)["causal_class"]=="timelike"
 assert x.rank()==y.rank()==2
 assert px.rank()==py.rank()==2

 # rank-one x, arbitrary rank-two y inside a 3-dimensional H:
 for alpha in (s.Integer(1),s.Integer(-2)):
  P=s.diag(1,0,0)
  orient=orientation(alpha*P,y,P,py)
  assert orient==0

 # Check full qubit rank-one R36/R37 examples using ACTUAL CFS formula:
 pts,weights,_=plan(s.Rational(1,6))
 Ps=[projector(p) for p in pts]
 assert all(P.rank()==1 for P in Ps)
 for i in range(5):
  for j in range(5):
   assert orientation(Ps[i],Ps[j],Ps[i],Ps[j])==0

 # Verify the fully supported 2x2 case where Px=Py=I:
 xx=s.Matrix([[2,1+s.I],[1-s.I,-1]])
 yy=s.Matrix([[3,s.I],[-s.I,-2]])
 assert xx.rank()==2 and yy.rank()==2
 assert orientation(xx,yy,s.eye(2),s.eye(2))==0

 # Embed a rank-2 timelike oriented pair in the process-derived GNS H6.
 E=s.zeros(6,3)
 for i in range(3):E[i,i]=1
 x6=E*x*E.T;y6=E*y*E.T;px6=E*px*E.T;py6=E*py*E.T
 assert orientation(x6,y6,px6,py6)==c

 result={
   "status":"R39 exact algebraic CFS temporal orientation obstruction; necessary representational capacity, not a physical law GEN",
   "fundamental_formula":"C(x,y)=i Tr(yx Py Px-xy Px Py)",
   "rank_one_any_H_theorem":"If either operator rank<=1, C=0 by trace cyclicity.",
   "all_ambient_complex_H_dim2_no_go":"Every selfadjoint 2x2 pair has C=0: rank1 case or both rank2 with Px=Py=identity.",
   "R36_R38_projector_pair_tests":{"rank_one_pair_count":25,
        "all_C_zero":True,"apparatus_inside_measure_but_no_CFS_temporal_orientation":True},
   "first_possible_ambient_H_dimension_for_nonzero_C":3,
   "explicit_H3_rank_two_timelike_pair":{"C":"101*sqrt(3)/3",
        "causal_type":"timelike","both_operator_ranks":2},
   "GNS_H6_embedded_same_C":True,
   "critical_correction":"R36-R38's observer-in-universal-measure projector models cannot ALONE implement the R30-R33 nonzero CFS temporal time-orientation. A future unified CFS instrument-in-measure model must use ambient H>=3 with at least rank-2 partially supported correlations AND do variational analysis there.",
   "scope":["The operator-rank statement is a known algebraic consequence, not original CFS physical discovery.",
     "H>=3 and local ranks>=2 are necessary, not sufficient for nonzero C.",
     "Other notions of experimental chronological order can exist in qubit quantum circuits, but not this specific CFS C.",
     "No Higgs, Born, GR, all natural constants or fundamental GTRCM microevent law generated."]}
 Path(__file__).with_name("r39_cfs_qubit_temporal_no_go.json").write_text(
   json.dumps(result,indent=2,ensure_ascii=False)+"\n")
 print("PASS R39: all 2D CFS operator pairs have identically zero C by rank/trace theorem.")
 print("PASS R39: 25 actual R36 qubit projector pairs have C=0.")
 print("PASS R39: H3 rank-2 timelike case has nonzero C; GNS H6 embedding consistent.")
 return result
if __name__=="__main__":check()
