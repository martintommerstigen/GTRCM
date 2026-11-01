#!/usr/bin/env python3
"""R38: Physical PROVENANCE is necessary for accessing a higher-order
difference hidden by the same CFS two-design action, even with two
unchanged internal apparatus atoms.

R37 muA/muB source-only first and second Bloch moments identical.
For source-only states P_u:
  Q_k(correlated) = E_u[P_u^{tensor k}] (same physical held source recipe);
  Q_k(independent) = (E_u[P_u])^{tensor k} (fresh unrelated re-prep).
Q1_A=Q1_B; Q2_A=Q2_B, but Q3_A != Q3_B, with
 Tr(P_east^{tensor3}(Q3_A-Q3_B))=-1/72.
For independent re-prep all k-copy quantum statistics coincide
because the one-copy density operator is the same.

Represent physically held source identity by a six-level orthogonal
classical record R (3-bit implementation suffices), with
 Omega_3=sum_r w_r |r><r| tensor P_r^{tensor3}.
Trace out R produces the correlated Q3. A physically synchronized
controlled source-preparation is STILL an imported mechanism;
unknown arbitrary quantum state cloning is NOT assumed.

This corrects an important potential overstatement in R37: a
mathematical third moment is not a physically accessible observation
until SOURCE PROVENANCE is actually retained across multiple preps.
"""
from pathlib import Path
import json
import sympy as s
from soelve_r37_fixed_instrument_third_moment import (
 distribution,source_only,same,E,projector,triple_response)

def aggregate_source(rho):
 src=source_only(rho)
 total=s.factor(sum(w for _,w in src))
 assert total==s.Rational(3,4)
 unique=[]
 for u,w in src:
  found=False
  for j,(old,p) in enumerate(unique):
   if same(old,u):
    unique[j]=(old,p+w);found=True;break
  if not found: unique.append((u,w))
 assert len(unique)==6,len(unique)
 return [(u,s.simplify(w/total)) for u,w in unique]

def copies(prepared,k):
 assert k in (1,2,3)
 dim=2**k
 A=s.zeros(dim)
 for u,w in prepared:
  P=projector(u)
  Q=s.kronecker_product(*([P]*k))
  A+=w*Q
 A=s.simplify(A)
 assert s.simplify(s.trace(A)-1)==0
 assert A.H==A
 return A

def independent(k,one):
 return s.kronecker_product(*([one]*k))

def run(out="r38_physical_source_provenance_no_go.json"):
 A=aggregate_source(distribution(s.pi/3))
 B=aggregate_source(distribution(s.pi/2))
 assert len(A)==len(B)==6
 q1a=copies(A,1);q1b=copies(B,1)
 q2a=copies(A,2);q2b=copies(B,2)
 q3a=copies(A,3);q3b=copies(B,3)
 assert q1a==q1b
 assert q2a==q2b
 assert q3a!=q3b
 delta=s.simplify(q3a-q3b)
 assert delta!=s.zeros(8)
 east=projector(E)
 east3=s.kronecker_product(east,east,east)
 response=s.simplify(s.trace(east3*delta))
 assert response==-s.Rational(1,72)
 assert s.simplify(s.trace(east3*q3a)-s.Rational(13,72))==0
 assert s.simplify(s.trace(east3*q3b)-s.Rational(7,36))==0

 # Every independently sampled k-tuple is built from same Q1, so
 # independently drawn sources are indistinguishable at ANY k, not
 # merely the first three tested.
 for k in (1,2,3):
  assert independent(k,q1a)==independent(k,q1b)
  assert s.simplify(s.trace(independent(k,q1a))-1)==0
 # In the same-source protocol k copies arise conditionally on ONE
 # physically held source recipe r. Register R must be included in the
 # apparatus; represent six orthogonal classical states |r>.
 # The block-diagonal joint cq-state Omega exists explicitly and is
 # positive because each block is w_r P_r^tensor3. Tr_R Omega=Q3.
 def classical_quantum(prepared):
  blocks=[]
  for j,(u,w) in enumerate(prepared):
   source=s.kronecker_product(*([projector(u)]*3))
   record=s.zeros(6);record[j,j]=1
   blocks.append(w*s.kronecker_product(record,source))
  Omega=s.simplify(sum(blocks,s.zeros(48)))
  assert Omega.shape==(48,48)
  assert s.simplify(Omega.H-Omega)==s.zeros(48)
  assert s.simplify(s.trace(Omega)-1)==0
  # Partial trace over the physical record is exactly the correlated source.
  reduced=s.zeros(8)
  for j in range(6):
   reduced+=Omega[8*j:8*(j+1),8*j:8*(j+1)]
  assert s.simplify(reduced-copies(prepared,3))==s.zeros(8)
  return Omega
 wa=classical_quantum(A);wb=classical_quantum(B)
 assert wa!=wb
 data={
   "status":"R38 exact conditional source provenance quantum theorem + 6-record implementations, not fundamental GTRCM law GEN",
   "same_two_embedded_apparatus_projectors_and_weights":True,
   "CFS_action_in_both":"1/6",
   "first_copy_density_matrices_equal":True,
   "correlated_same_source_second_copy_moment_equal":True,
   "correlated_same_source_third_copy_moment_different":True,
   "three_copy_east_witness_probability":{"A":"13/72","B":"7/36","A_minus_B":"-1/72"},
   "fresh_independent_repreparations_any_k_indistinguishable":True,
   "physical_provenance_register":{"classical_orthogonal_source_recipes":6,
       "register_qubit_capacity_sufficient":3,
       "joint_classical_quantum_dimension":48,
       "partial_trace_register_yields_correlated_Q3":True},
   "key_conclusion":"Without a physically retained SAME-SOURCE preparation relation, all independent-draw multi-copy quantum experiments have identical statistics. With physical provenance across three preparations, an actual east-referenced third-order witness can distinguish the otherwise identical CFS minimizers.",
   "open":["The record and conditional repeated quantum preparations are chosen physical capabilities; not derived from CFS minimizing rho.",
      "Unknown arbitrary quantum-state cloning is not assumed: the source is an embodied classical control recipe that can prepare three samples.",
      "Only two known source distributions in restricted rank-one CFS are considered, not an empirical GTRCM law-selection experiment.",
      "No full real CFS observer gravitational backreaction or dynamics of universal measure is generated."]}
 Path(out).write_text(json.dumps(data,indent=2,ensure_ascii=False)+"\n")
 print("PASS R38: Q1 and correlated Q2 identical; correlated Q3 differs by -1/72 operationally.")
 print("PASS R38: ANY number of independent copies is indistinguishable from shared Q1.")
 print("PASS R38: six-level PHYSICAL recipe record jointly prepares three copies, partial trace returns Q3.")
 return data
if __name__=="__main__":run()
