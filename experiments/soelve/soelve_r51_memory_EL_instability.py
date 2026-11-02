#!/usr/bin/env python3
"""R51: R50's lifted "minimum" is NOT stationary under full CFS variations.

For one explicit orthogonal recipe register embedding in H=C3⊗C32,
R50's optimum along a one-parameter family t*=44/79 has 32 mutually
orthogonal pure rank1 correlations, with masses:
  shared P0 apparatus: 79/948 = 1/12
  11 A-source recipes: 35/948 each
  8 B-SIC source recipes: 44/948 each
  12 B-MUB source recipes: 11/948 each.
All are local trace-one CFS spin1 admissible pure rank1 projectors.

Since L(P_i,P_j)=delta_ij/2, S0=sum_i w_i²/2=29/1422.
The necessary EL response on each support point is ell(P_i)=w_i/2.
Thus unequal weights FAIL first-order support EL stationarity.

Even keeping the *same apparatus atom and exact apparatus mass*,
transfer delta>0 from one B-SIC source to one B-MUB source:
 S(delta)-S0 = delta*(11-44)/948+delta²
              = -11*delta/316+delta² <0 for small delta.

STRONGER: choose a pure new source Q=|e1><e1| tensor |r0><r0|
with e1 orthogonal to P0's e0, and r0 identical to the
apparatus's tag. This Q is orthogonal to ALL 32 tagged source
projectors and to P0, so its EL potential is zero:
  ell(Q)=0 < S0.
Transferring delta from a B-SIC source to the new Q gives
 S(delta)-S0=-(44/948)*delta+delta²
              = -11*delta/237+delta² <0.
Both preserve total volume, integrated trace, apparatus atom/mass
and bound T=2S<2; all correlations rank1 and all temporal C=0.

Hence adding actual orthogonal memory does NOT preserve R49
minimization or R47 EL conditions. It is invalid to claim a
self-consistent endogenous CFS physical witness from the
unchanged R49 action without re-solving the full enlarged problem.

This is exact conditional math for a chosen register encoding, not
a theorem about every physical memory encoding or full CFS dynamics.
"""
import json
from pathlib import Path
import sympy as s

DEN=s.Integer(948)
APP=s.Rational(79,948)
WA=s.Rational(35,948)
WH=s.Rational(44,948)
WL=s.Rational(11,948)
S0=s.Rational(29,1422)
DEL=s.symbols("delta",real=True,nonnegative=True)

def action(weights):
    return s.factor(sum((w*w for w in weights),s.S.Zero)/2)

def weights():
    return [APP]+[WA]*11+[WH]*8+[WL]*12

def checks():
    ww=weights()
    assert len(ww)==32
    assert sum(ww)==1
    assert APP==s.Rational(1,12)
    assert action(ww)==S0
    assert len(set(ww))==4
    assert WH>WA>WL>0
    # CFS EL potential at support P_i: sum_j w_j L(P_i,P_j)=w_i/2.
    assert APP/2!=WA/2 and WH/2!=WL/2
    # Source-only weight redistribution, same physical P0 apparatus.
    local=s.factor(DEL*(WL-WH)+DEL*DEL)
    assert s.simplify(local-(DEL**2-s.Rational(11,316)*DEL))==0
    # Newly admissible rank1 source Q orthogonal to all old correlations.
    # Born trace between Q and original lifted apparatus is zero,
    # because system e1 is perpendicular to instrument system e0.
    e0=s.Matrix([1,0,0]);e1=s.Matrix([0,1,0])
    r0=s.Matrix([1,0])
    P=s.kronecker_product(e0*e0.T,r0*r0.T)
    Q=s.kronecker_product(e1*e1.T,r0*r0.T)
    assert P.rank()==Q.rank()==1
    assert s.trace(P)==s.trace(Q)==1
    assert P*Q==s.zeros(6)
    # Other 31 records are orthogonal to r0 by construction.
    # Therefore EL(Q)=0 < S0 independent of sources' system vectors.
    new=s.factor(-WH*DEL+DEL*DEL)
    assert s.simplify(new-(DEL**2-s.Rational(11,237)*DEL))==0
    small=s.Rational(1,1000)
    assert 0<small<WL and small<WH
    assert local.subs(DEL,small)<0
    assert new.subs(DEL,small)<0
    assert 2*(S0+local.subs(DEL,small))<2
    assert 2*(S0+new.subs(DEL,small))<2
    return {"mass_sum":"1",
         "apparatus_mass_unchanged":"1/12",
         "initial_action":"29/1422",
         "source_weight_transfer_exact_excess":str(local),
         "new_rank1_operator_EL_potential":"0",
         "new_orthogonal_operator_exact_excess":str(new),
         "finite_delta":"1/1000",
         "source_transfer_action":str(S0+local.subs(DEL,small)),
         "new_operator_action":str(S0+new.subs(DEL,small)),
         "both_strict_feasible_descent":True}

def run(out="r51_lifted_memory_EL_violation_with_apparatus_fixed.json"):
    proof=checks()
    report={"status":"R51 exact NEG/DER: orthogonal memory-register lift of R49 fails necessary full CFS EL; both source-only weight transfer and new operator allow action descent while apparatus remains fixed",
      "sector":"CFS spin1 on H=C3 tensor C32, 32 pure orthogonal rank1 local correlations, all trace1",
      "source_of_lift":"R50's particular orthogonal classical recipe encoding with common P0⊗r0 apparatus mass1/12",
      "weight_types":{"apparatus":"79/948","A_11":"35/948",
                      "B_SIC_8":"44/948","B_rotated_MUB_12":"11/948"},
      "proof":proof,
      "source_weight_descent_while_apparatus_fixed":True,
      "off_support_EL_inequality_fails":"ell(Q)=0 < S0 for Q=e1⊗r0 orthogonal to all existing tagged rank1 projectors",
      "all_temporal_C_zero":True,
      "important_limitation":"This invalidates R50 lifted-family optimum as a CFS EL minimizer, not R49's exact old H3 2-design theorem and not the existence of full physically self-consistent CFS states.",
      "not_claimed":["All physical memory encodings cause this failure.",
          "Nature performs either descent.",
          "Physical timelike structure or a GTRCM microevent rule was generated."]}
    Path(out).write_text(json.dumps(report,ensure_ascii=False,indent=2)+"\n")
    print("PASS R51: lifted 32-tag measure fails necessary support EL and external rank1 insertion EL.")
    print("PASS R51: two exact descent directions with shared apparatus mass unchanged.")
    return report
if __name__=="__main__":run()
