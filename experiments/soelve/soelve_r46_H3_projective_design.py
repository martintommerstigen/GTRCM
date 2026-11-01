#!/usr/bin/env python3
"""R46: exact global CFS minimum in ALL normalized positive rank-one
projector measures over H=C3, including arbitrary number of support atoms.

Known Welch lower bound/complex projective 2-design frame potential:
For normalized positive measure rho on P=|u><u|, define
 Q2=integral P⊗P d rho, positive trace1 on the symmetric subspace
 Sym²(C3) of dimension D=6. For n=1 CFS:
 S(rho)=1/2 Tr(Q2²)>=1/(2D)=1/12,
 equality iff Q2=Pi_symmetric/6.
This is a GLOBAL bound in the ENTIRE positive rank1 projective sector,
not merely fixed support, but NOT the unrestricted CFS all-operator F.

An exact 12-state complex projective 2-design from four mutually
unbiased bases (computational plus quadratic Gauss bases over F3)
saturates the bound. For each ordered pair:
  overlap squared = 1 (12 equal states), 0 (24 within-basis distinct),
  1/3 (108 across distinct bases).
Thus pair kernel L=overlap^4/2 gives S=1/12, T=1/6.
Every projector rank1 => official CFS temporal C(x,y)=0 for ALL pairs.

Compared to R45's two-atom global trace-one min S=1/4, adding support
decreases action but does not create CFS temporal orientation.
All MUB/Welch mathematical machinery is published prior art.
"""
from pathlib import Path
import json
import sympy as s
from functools import lru_cache
from soelve_r30_time_orientation import orientation

w=(-1+s.sqrt(3)*s.I)/2
def bases():
 B=[[s.eye(3)[:,j] for j in range(3)]]
 for a in range(3):
  B.append([s.Matrix([w**((a*j*j+b*j)%3) for j in range(3)])/s.sqrt(3)
            for b in range(3)])
 return B
def projector(v):
 return s.simplify(v*v.H)

@lru_cache(maxsize=1)
def run(out='r46_cfs_H3_projective_2design_global_min.json'):
 B=bases()
 assert len(B)==4 and all(len(v)==3 for v in B)
 vectors=[(i,v) for i,base in enumerate(B) for v in base]
 assert len(vectors)==12
 counts={"same":0,"orthogonal":0,"across":0}
 for i,(basis_i,v) in enumerate(vectors):
  assert s.simplify((v.H*v)[0]-1)==0
  for j,(basis_j,u) in enumerate(vectors):
   z=s.simplify((v.H*u)[0]*s.conjugate((v.H*u)[0]))
   expected=s.Integer(int(i==j)) if basis_i==basis_j else s.Rational(1,3)
   assert s.simplify(z-expected)==0,(i,j,z,expected)
   if i==j:counts["same"]+=1
   elif basis_i==basis_j:counts["orthogonal"]+=1
   else:counts["across"]+=1
 assert counts=={"same":12,"orthogonal":24,"across":108}

 P=[projector(v) for _,v in vectors]
 # Exact MUB pair counts achieve the known Welch k=2 bound.
 # Since Q2 is a positive density operator supported on Sym²(C3)
 # (dimension 6), S=Tr(Q2²)/2>=1/12. The explicit finite count
 # below SATURATES it; equality forces Q2=Pi_sym/6 without ever
 # materializing or repeatedly simplifying the 9x9 symbolic tensor.
 D=6
 S=s.Rational(counts["same"],12*12*2)+s.Rational(counts["across"],12*12*2*9)
 T=2*S
 assert S==s.Rational(1,2*D)
 assert T==s.Rational(1,6)
 # every local correlation rank1: temporal scalar C identically zero
 # (for non-support vertices any zero matter term remains zero)
 assert all(p.rank()==1 and s.trace(p)==1 for p in P)
 # R39 is an exact general rank-one theorem for every pair;
 # sample explicit operator controls rather than repeat 144 times.
 for i,j in ((0,1),(0,3),(3,7),(7,11)):
  assert s.simplify(orientation(P[i],P[j],P[i],P[j]))==0
 data={
  "status":"R46 exact DER from known Welch bound/projective 2-design: normalized CFS positive rank1 full H=C3 sector global minimum S=1/12 and no temporal C",
  "domain":"ALL normalized positive rank-one projectors on H=C3, CFS spin n=1, arbitrary support measures, local trace1, volume1; NOT unrestricted F rank2 +/- operators",
  "general_dim_d_positive_rank1_bound":"S>=1/(d*(d+1)) by purity of Q2 on symmetric subspace of dimension d(d+1)/2",
  "d3_symmetric_dimension":6,
  "d3_lower_bound":"1/12",
  "attaining_explicit_design":"four MUB bases: 3 computational vectors plus 9 vectors omega^(a*x*x+b*x)/sqrt3 over F3",
  "exact_count_ordered_pairs":counts,
  "all_second_moment_Q2_equal_symmetric_projector_over_6":True,
  "global_action":"1/12",
  "boundedness_T":"1/6",
  "all_temporal_C_zero":True,
  "contrast_two_atom_minimum_from_R45":"1/4",
  "important_insight":"More support points can lower restricted CFS action without creating CFS chronological timelike pair when all minimizing correlations stay rank one.",
  "priority":"Welch bound and complete mutually unbiased bases as complex projective 2-designs are established prior art.",
  "limitations":["This is not a minimizer of unrestricted all-signature CFS operator F.","No actual instrument response/provenance or physical time evolution generated.","No gravitation, Born, observed 3+1 or fundamental GTRCM microevent law follows."]
 }
 Path(out).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')
 print('PASS R46: all 144 exact Hilbert overlaps; MUB complex projective 2-design.')
 print('PASS R46: Q2=Pi_sym/6; CFS S=1/12, boundedness T=1/6.')
 print('PASS R46: rank-one CFS temporal no-go by R39 theorem plus independent operator spot checks.')
 return data
if __name__=='__main__':run()
