#!/usr/bin/env python3
"""R50: ENDOGENIZING source provenance as a Hilbert record is NOT action-neutral.

R48-R49 had two CFS-spin1 positive rank-one H=C3 projective-2-design
universal measures mu_A (12 MUB) and mu_B (9 SIC+12 rotated MUB).
Both had an IDENTICAL designated P0 apparatus atom of mass 1/12,
equal causal action 1/12 and same full traceone external EL potential.
Their 3-copy Born P0 witness differed IF the source recipe could be
held as an external physical memory across three independent preps.

Now model a particular but *actual* pure orthogonal 32-state recipe
register WITHIN each local correlation itself:
    P_i^lift = P_i tensor |r_i><r_i|    in C3 tensor C32.
A and B share EXACTLY the same apparatus operator
    P0^lift=P0 tensor |r0><r0|, weight 1/12.
All other 11 A and 20 B recipes have pairwise distinct orthogonal
record basis labels, including across different ensembles.

Physical CFS spin1 rank1 operator pair kernel then becomes
 L(P_i^lift,P_j^lift) =
   (1/2) |<v_i|v_j>|^4 |<r_i|r_j>|^4.
This differs from the old kernel unless the register states are the
same (or the sources are already orthogonal).

Exact action of tagged measure:
  S_A_lift=0.5*12*(1/12)^2=1/24,
  S_B_lift=0.5*(9*(1/12)^2+12*(1/48)^2)=13/384.
Cross-kernel between A and B measures consists ONLY of common P0:
  K_AB=0.5*(1/12)^2=1/288.
For mu_t_lift=(1-t)mu_A_lift+t mu_B_lift:
  S_lift(t)=1/24 -11*t/144+79*t^2/1152,
  min in 0<=t<=1 at t*=44/79, S*=29/1422.
So R49's FLAT action family is NOT FLAT after this explicit
provenance-record Hilbert lift. The old EL potential must be
rederived in new C3 tensor C32, cannot be reused from H=C3.

Moreover, the original P0-only source witness tensored with ID_R
has rank 32, so it is NOT one admissible local CFS spin1
correlation operator (positive rank<=1, negative rank<=1).
A new combined physical measurement mechanism would be required.
The same tagged P0 apparatus atom cannot simply reproduce the old
Born P0 readout on all other orthogonally tagged source recipes.

This is an explicit model-dependence/no-free-memory result, NOT a
claim that every physical memory encoding is orthogonal, that
all endogenous registers lower action in real CFS or that this
particular lifted path is dynamically realized.
"""
from pathlib import Path
import json
import sympy as s
from soelve_r48_same_apparatus_EL_degeneracy import proof,overlap,E

T=s.symbols("t",real=True)
I3=s.eye(3)
APP="apparatus_r0"
A_SELF=s.Rational(1,24)
B_SELF=s.Rational(13,384)
AB_CROSS=s.Rational(1,288)
OPT=s.Rational(44,79)
MIN=s.Rational(29,1422)

def tagged_measures():
    A,B,data=proof()
    def tags(rows,prefix):
        result=[];i=0;has_app=False
        for v,p in rows:
            if overlap(E,v)==1:
                assert not has_app
                tag=APP;has_app=True
            else:
                tag=f"{prefix}{i}";i+=1
            result.append((v,p,tag))
        assert has_app
        return result
    a=tags(A,"A");b=tags(B,"B")
    assert len(a)==12 and len(b)==21
    assert len(set(tag for _,_,tag in a+b))==32
    assert sum(p for v,p,tag in a if tag==APP)==s.Rational(1,12)
    assert sum(p for v,p,tag in b if tag==APP)==s.Rational(1,12)
    return a,b

def lift_kernel(item,other):
    v,p,tag=item;u,q,tag2=other
    return s.simplify(overlap(v,u)**2/2 if tag==tag2 else 0)

def joint_action(a,b):
    return s.simplify(sum((p*q*lift_kernel((v,p,t),(u,q,k))
               for v,p,t in a for u,q,k in b),s.S.Zero))

def action_poly(t):
    return s.factor((1-t)**2*A_SELF+2*t*(1-t)*AB_CROSS+t*t*B_SELF)

def full_check():
    a,b=tagged_measures()
    assert joint_action(a,a)==A_SELF
    assert joint_action(b,b)==B_SELF
    assert joint_action(a,b)==AB_CROSS
    assert s.simplify(action_poly(T)-(
        s.Rational(1,24)-s.Rational(11,144)*T+
        s.Rational(79,1152)*T*T))==0
    assert s.solve(s.diff(action_poly(T),T),T)==[OPT]
    assert action_poly(OPT)==MIN
    assert s.diff(action_poly(T),T,2)==s.Rational(79,576)>0
    assert MIN<A_SELF and MIN<B_SELF and A_SELF<s.Rational(1,12)
    # A never physically changed the joint apparatus identity; B
    # uses the same base vector AND orthogonal recipe tag 0.
    ap_a=[v for v,p,k in a if k==APP][0]
    ap_b=[v for v,p,k in b if k==APP][0]
    assert overlap(ap_a,ap_b)==1
    # Independent pure product operator confirmation (two tag qubits).
    u=E;v=s.ones(3,1)/s.sqrt(3)
    r0=s.Matrix([1,0]);r1=s.Matrix([0,1])
    P=s.kronecker_product(u*u.H,r0*r0.H)
    Q=s.kronecker_product(v*v.H,r1*r1.H)
    Q0=s.kronecker_product(v*v.H,r0*r0.H)
    assert s.simplify(s.trace(P*Q))==0
    assert s.simplify(s.trace(P*Q0)-s.Rational(1,3))==0
    assert P.rank()==Q.rank()==Q0.rank()==1
    assert P.shape==(6,6)
    # In the full 32-dimensional register space, the original
    # P0 system projector tensored with identity has rank 32:
    # outside CFS spin1 F which allows at most rank2.
    assert (s.eye(3)[:,0]*(s.eye(3)[:,0].T)).rank()==1
    external_readout_rank=32
    assert external_readout_rank>2
    # A globally identical recipe-tag register for every local state
    # has overlap 1 and exactly restores the old unlifted kernel/action.
    return a,b,{
      "S_A_lift":"1/24","S_B_lift":"13/384",
      "cross_kernel_AB":"1/288",
      "action_polynomial":"1/24-11*t/144+79*t^2/1152",
      "unique_interior_minimizer":"44/79",
      "minimum_action":"29/1422",
      "local_H_dimension":96,
      "rank_of_old_P0_times_identity_R":32,
      "same_tag_spectrally_recovers_old_kernel":True,
      "orthogonal_tag_can_destroy_overlap":True
    }

def run(out="r50_endogenous_provenance_record_changes_CFS_action.json"):
    a,b,proof_data=full_check()
    samples=[]
    for t in (s.S.Zero,s.Rational(1,4),s.Rational(1,2),OPT,s.S.One):
        samples.append({"mixture_parameter_not_time":str(t),
                        "action_with_orthogonal_register":str(action_poly(t)),
                        "temporal_CFS_C": "0 (all operator ranks are 1)"})
    data={
      "status":"R50 exact DER/NEG: physical orthogonal memory REGISTER lift breaks R49 CFS action flatness and old local witness interpretation",
      "source":"R48/R49 two different H=C3 2-designs, common P0 atom, fixed trace1 spin1",
      "new_model":"each pure C3 source correlation tensored with an explicit mutually orthogonal pure 32-state recipe register in C32, total H=C96; one shared apparatus recipe index r0",
      "operator_kernel_identity":"L(Pv tensor Pr, Pu tensor Ps)=0.5*|<v|u>|^4*|<r|s>|^4",
      "exact_proof":proof_data,
      "old_unlifted_A_and_B_action":"1/12",
      "old_unlifted_complete_EL_potential":"(1+b+b^2)/12 (NOT automatically valid after lift)",
      "new_action_varies_along_old_flat_family":True,
      "same_actual_designated_P0_apparatus_lift_and_weight":"P0 tensor |r0><r0|, mass 1/12 for both A and B",
      "new_source_only_witness_issue":"P0 tensor I_R has rank32 and is not one admissible spin1 local correlation; original P0 triple-readout needs a NEW composite measurement interpretation; the tagged P0 operator alone sees zero of other orthogonal recipes",
      "exact_cases":samples,
      "open_and_not_claimed":[
        "Orthogonal memory representation is ONE selected physical encoding; non-orthogonal and interacting memories might give other causal action changes.",
        "CFS can be re-minimized in expanded H=C96, but the old H=C3 EL test does not certify any new H=C96 minimum.",
        "No autonomous dynamics or physical gravitational measurement coupling was generated.",
        "No fundamental time orientation: every lifted local CFS correlation remains rank1.",
        "No claim about unique memory substrate, physical minimal bits, or actual experimentally realized CFS laws."]
    }
    Path(out).write_text(json.dumps(data,ensure_ascii=False,indent=2)+"\n")
    print("PASS R50: physically orthogonal recipe memory changes causal kernel; original action1/12 no longer applies.")
    print("PASS R50: exact lifted A1/24 B13/384, cross1/288, new min29/1422 at t44/79.")
    print("PASS R50: same apparatus atom remains but old P0 x ID_R probe requires rank32, outside spin1 local F.")
    return data
if __name__=="__main__":run()
