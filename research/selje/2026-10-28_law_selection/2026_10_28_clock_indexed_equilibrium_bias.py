#!/usr/bin/env python3
"""Selje exact stationary bias audit of full physically coupled clock+source,
with clock-induced state transition R. Row-scaled physically different
dynamics can have identical clock-indexed sequence law but different
unconditional physical state-time occupancy. This is standard CTMC time
change, not fundamental GTRCM GEN.

Let G=Q+Lambda(R-I), G'=D G, D positive. Finite irreducible stationary
pi G=0 -> pi'_i=(pi_i/c_i)/sum_j pi_j/c_j.
Clock event Palm distribution pre-clock i is pi_i lambda_i /
sum pi lambda. It is IDENTICAL across time-scaled laws since
pi'_i lambda'_i ∝ pi_i lambda_i.
Conditioning only on own clock ticks hides physical time-occupancy shift.
A physical reference ticking at state-independent hazard exposes it.
"""
import json,sympy as S
from pathlib import Path
root=Path(__file__).parent
data=json.loads((root/"2026_10_28_selfclock_statewise_gauge_results.json").read_text())
n=8
Q=S.Matrix([[S.Rational(x) for x in r] for r in data["base_non_clock_Q"]])
R=S.Matrix([[S.Rational(x) for x in r] for r in data["tick_clock_update"]])
L=S.diag(*[S.Rational(x) for x in data["clock_hazards"]])
D=S.diag(*[S.Rational(x) for x in data["rate_factors"]])
G=Q+L*(R-S.eye(n))
G2=D*G
assert G!=G2
for X in [G,G2]:
  assert all(sum(X.row(i))==0 for i in range(n))
  assert X.rank()==n-1
def stationary(X):
    A=X.T.copy()
    A[n-1,:]=S.ones(1,n)
    b=S.zeros(n,1);b[n-1]=1
    p=A.inv()*b
    assert all(q>0 for q in p)
    assert (p.T*X)==S.zeros(1,n)
    return p
pi=stationary(G);pi2=stationary(G2)
expected=S.Matrix([pi[i]/D[i,i] for i in range(n)])
expected/=sum(expected)
assert pi2==expected
assert pi!=pi2
pre=S.Matrix([pi[i]*L[i,i] for i in range(n)])
pre/=sum(pre)
pre2=S.Matrix([pi2[i]*(D*L)[i,i] for i in range(n)])
pre2/=sum(pre2)
assert pre==pre2
# Clocked full state, physical sample path invariant in event index.
K=(L-Q).inv()*L*R
assert pre.T*R*K==pre.T*R # post-tick stationary K after prep R
res={"status":["REP","DER","DEM","NEG","OPEN"],
 "source":"Selje statewise self-clock law alias plus classical stationary time-change and Palm event-sampling theorem",
 "full_G":[[str(G[i,j]) for j in range(n)]for i in range(n)],
 "full_Gprime":[[str(G2[i,j]) for j in range(n)]for i in range(n)],
 "continuous_model_stationary_pi":[str(x) for x in pi],
 "scaled_model_stationary_pi":[str(x) for x in pi2],
 "same_clock_event_prestate_distribution":[str(x) for x in pre],
 "stationarity_theorem":"If G'=D G for irreducible finite CTMC, pi'_i=(pi_i/c_i)/normalization. Clock hazard Lambda'=D Lambda gives identical pre-clock-event Palm state distribution nu_i ∝ pi_i lambda_i even though unconditional full microstate occupancy differs.",
 "physical_claims":["A SECOND physically independent reference with hazard not co-scaled by c can access the occupancy difference in its own tick-indexed repertoire.",
   "Unconditional time occupancy is an analyst-defined CTMC stationary law; physical access requires an actual independently ticking measuring channel."],
 "limits":["Chosen state, event rates, clock R and time parameter remain REP, not derived physics.",
           "Reversibility/detailed balance of full G not presumed or needed.",
           "Global stationary distribution of a finite ensemble may not be accessible by a single resource-limited agent.",
           "No fundamental spacetime, thermal Gibbs, Born or constants are selected."]}
path=Path(__file__).with_name("2026_10_28_clock_indexed_equilibrium_bias_results.json")
path.write_text(json.dumps(res,ensure_ascii=False,indent=2))
print("PASS physical full G, 8-state irreducible stationary pi differs from D-scaled pi; own-clock Palm pi identical")
print("pi",list(pi));print("pi'",list(pi2));print("sampled pre-clock",list(pre))
print("SAVED",path)
