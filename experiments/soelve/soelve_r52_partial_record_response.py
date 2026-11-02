#!/usr/bin/env python3
"""R52: Exact CFS action vs CONTINUOUS physical record distinguishability.

Extend R48/R49 2-design sources from H=C3 to H=C3 tensor C33,
and use one chosen normalized physical pure register for EACH
of the 32 distinct labeled recipes in A union B:
 r_i(eta)=sqrt(1-eta)|carrier>+sqrt(eta)|tag_i>,
 0<=eta<=1.
Same source/app roles in both, common P0 instrument recipe tag0.
For i!=j, <r_i|r_j>=1-eta (phase0) and for i=j overlap1.

For pure projector x_i=P_i tensor |r_i><r_i|, the CFS n1 kernel
is the original rank1 kernel TIMES |<r_i|r_j>|^4.
Let f=(1-eta)^4. From 2-design untagged A/B action and cross=1/12;
from orthogonal-tag R50 A=1/24, B=13/384, AB=1/288:
   S_A(eta)=f/12+(1-f)/24,
   S_B(eta)=f/12+(1-f)*13/384,
   K_AB(eta)=f/12+(1-f)/288,
   S_mix(t,eta)=f/12+(1-f)*(1/24-11*t/144+79*t²/1152).
At eta=0 memory tags physically indistinguishable, S_mix=1/12
for ALL mixture t (R49).
For ANY eta>0 memory tags physically partially distinguishable,
S_mix no longer flat in t; unique minimum in t is t=44/79,
BUT R51 proved this chosen optimum is NOT a full CFS EL stationary
measure when tags become orthogonal. No physical microevent is derived.

The action splitting of A and B for any eta>0:
 S_A(eta)-S_B(eta)=[1-(1-eta)^4]/128 >0.

Pure two-recipe register trace distance is
 D=sqrt(1-|<r_i|r_j>|²)=sqrt(1-(1-eta)^2).
Thus distinguishing stored provenance cannot be treated as
action-neutral. No thermodynamic minimal-memory-cost theorem claimed:
this is ONE chosen Hilbert product embedding, not universal physics.
"""
import json
from pathlib import Path
import sympy as s

eta,t=s.symbols("eta t",real=True)
f=(1-eta)**4
SA0=SB0=K0=s.Rational(1,12)
SA1=s.Rational(1,24)
SB1=s.Rational(13,384)
K1=s.Rational(1,288)
OPT=s.Rational(44,79)
MIN1=s.Rational(29,1422)
def action_A(q):
 return s.factor(SA1+(1-q)**4*(SA0-SA1))
def action_B(q):
 return s.factor(SB1+(1-q)**4*(SB0-SB1))
def cross(q):
 return s.factor(K1+(1-q)**4*(K0-K1))
def action(q,lam):
 return s.factor((1-lam)**2*action_A(q)+
   2*lam*(1-lam)*cross(q)+lam**2*action_B(q))
def validate():
 expected=s.factor(f*s.Rational(1,12)+(1-f)*(
     s.Rational(1,24)-s.Rational(11,144)*t+
     s.Rational(79,1152)*t*t))
 assert s.simplify(action(eta,t)-expected)==0
 assert action(0,t)==s.Rational(1,12)
 assert action(1,t)==s.factor((79*t*t-88*t+48)/1152)
 assert s.simplify(action_A(eta)-action_B(eta)-
       (1-f)/128)==0
 assert s.simplify(s.diff(action(eta,t),t).subs(t,OPT))==0
 assert s.simplify(action(eta,OPT)-
       (f*s.Rational(1,12)+(1-f)*MIN1))==0
 assert s.simplify(s.diff(action(eta,t),t,2)-
       (1-f)*s.Rational(79,576))==0
 # Direct independent 9x9 complex tensor operator spectral trace:
 # system source overlap1/3, record overlap1-eta=16/25.
 q=s.Rational(9,25)
 e0=s.Matrix([1,0,0]);u=s.ones(3,1)/s.sqrt(3)
 a=s.Matrix([s.Rational(4,5),s.Rational(3,5),0])
 b=s.Matrix([s.Rational(4,5),0,s.Rational(3,5)])
 assert (a.T*b)[0]==1-q
 P=s.kronecker_product(e0*e0.T,a*a.T)
 Q=s.kronecker_product(u*u.T,b*b.T)
 assert P.shape==Q.shape==(9,9)
 assert P.rank()==Q.rank()==1
 L=s.simplify(s.trace(P*Q)**2/2)
 assert s.simplify(L-s.Rational(1,18)*(1-q)**4)==0
 for v in (s.Rational(1,100),s.Rational(1,4),s.Rational(1,2),s.S.One):
  assert action_A(v)>action_B(v)
  assert s.diff(action(v,t),t,2)>0
  assert action(v,OPT)<action(v,0)
  assert action(v,OPT)<action(v,1)
 return {"kernel_rule":"L_lift=L_old*|<r_i|r_j>|^4",
    "pair_record_overlap":"1-eta",
    "pair_record_trace_distance":"sqrt(1-(1-eta)^2)",
    "action_A":"1/24+(1-eta)^4/24",
    "action_B":"13/384+19*(1-eta)^4/384",
    "action_A_minus_B":"(1-(1-eta)^4)/128",
    "mixed_action":"(1-eta)^4/12+(1-(1-eta)^4)*(79*t^2-88*t+48)/1152",
    "mixture_unique_minimizer_for_eta_positive":"44/79",
    "action_at_mixture_min":"(1-eta)^4/12+(1-(1-eta)^4)*29/1422"}

def run(out="r52_partial_record_distinguishability_CFS_action.json"):
 proof=validate()
 cases=[]
 for v in (s.S.Zero,s.Rational(1,100),s.Rational(1,4),s.Rational(1,2),s.S.One):
  cases.append({"record_distinguishability_parameter_eta":str(v),
      "A_action":str(action_A(v)),"B_action":str(action_B(v)),
      "cross_action":str(cross(v)),
      "action_at_t_0":str(action(v,0)),
      "action_at_t_44_over_79":str(action(v,OPT))})
 outdata={"status":"R52 conditional exact REP/DER/NEG: any nonzero orthogonal-label record admixture splits prior CFS-flat designs under a selected tensor Hilbert encoding",
   "chosen_embedding":"32 recipe labels each in Hilbert C33 record, r_i=sqrt(1-eta)|carrier>+sqrt(eta)|tag_i>",
   "shared_P0_instrument_label_and_mass":"same r0 in both, mass 1/12",
   "proof":proof,
   "samples":cases,
   "essential_caveat":"Changing memory distinguishability within enlarged Hilbert changes universal action; even the re-optimized restricted mixture is NOT by itself full EL/global CFS stationary. R51 demonstrates EL violation at eta=1.",
   "open":["Need one physical autonomous memory/source/instrument rule, not just a freely set parameter eta or mixture t.",
      "No Born emergence, time orientation, GR, QFT or actual empirical GTRCM physics.",
      "The selected pure-record product embedding is NOT claimed universal for all physical memory encodings."]}
 Path(out).write_text(json.dumps(outdata,ensure_ascii=False,indent=2)+"\n")
 print("PASS R52: exact CFS kernel response under partial distinguishability; H=C3 tensor C33.")
 print("PASS R52: any eta>0 splits action of A/B and the old R49 flat family.")
 return outdata
if __name__=="__main__":run()
