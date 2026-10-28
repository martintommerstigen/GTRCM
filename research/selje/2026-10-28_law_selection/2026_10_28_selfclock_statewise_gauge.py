#!/usr/bin/env python3
"""Selje GTRCM: finite fully coupled source+meter+witness, a physical clock
that changes microstate, exact clock-sampled observational gauge under
state-dependent row scaling (nontrivial, not only global clock units).

Standard CTMC event-indexing/time-change algebra, independently applied to
physical recursive source-meter-clock backreaction. No universal physics GEN.
All 8 states (x,m,w) in GF2^3. Q non-clock transitions:
  x flips at rate 2+2m+w (witness state changes later source dynamics)
  m flips at 1+2x (source changes physical meter dynamics)
physical clock at rate lambda(x,m,w)=1+x+2m+w.
At physical clock event: m flips, w flips iff x (R deterministic).
So observer influences and is influenced inside same world.

Independent state-dependent positive c(x,m,w) scales EVERY physical
non-clock event and the same internal clock hazard in that state:
  Q'=D Q, Lambda'=D Lambda.
Embedded transition at ACTUAL internal clock ticks K=(Lambda-Q)^(-1)Lambda R
is rigorously identical K' by matrix factorization. This is neither
a gauge of full physics (independent physical reference detects change)
nor an external analytic observation.

Mathematical readout assumes actual ticked finite state is able to persist
as a trace for sequential statistics; the selected w update does not
make full state readable to one participant for free.
"""
import sympy as S,json
from pathlib import Path
from fractions import Fraction as F

states=[(x,m,w) for x in range(2) for m in range(2) for w in range(2)]
I={s:i for i,s in enumerate(states)}
n=len(states)
Q=S.zeros(n);R=S.zeros(n);lambdas=[];factors=[]
for i,(x,m,w) in enumerate(states):
  qx=S.Rational(2+2*m+w)
  qm=S.Rational(1+2*x)
  j=I[(1-x,m,w)]
  k=I[(x,1-m,w)]
  Q[i,j]+=qx;Q[i,k]+=qm
  Q[i,i]-=qx+qm
  R[i,I[(x,1-m,w^x)]]=1
  lambdas.append(S.Rational(1+x+2*m+w))
  factors.append(S.Rational(4+3*x+2*m+w,2))
L=S.diag(*lambdas)
D=S.diag(*factors)
Qprime=D*Q;Lprime=D*L
K=(L-Q).inv()*L*R
Kprime=(Lprime-Qprime).inv()*Lprime*R
assert K==Kprime
assert all(sum(K.row(i))==1 for i in range(n))
assert all(v>=0 for v in K)
assert Q!=Qprime and L!=Lprime
assert any(S.simplify(K[i,j])!=S.Rational(1,n) for i in range(n)for j in range(n))
# Clock tick alters actual source+meter+witness:
assert all(R[i,I[(x,1-m,w^x)]]==1 for i,(x,m,w) in enumerate(states))
# Verify physical conditional fully coupled source, meter and witness:
assert Q[I[(0,0,0)],I[(1,0,0)]]!=Q[I[(0,1,0)],I[(1,1,0)]]
assert Q[I[(0,0,0)],I[(0,1,0)]]!=Q[I[(1,0,0)],I[(1,1,0)]]
assert Q[I[(0,0,0)],I[(1,0,0)]]!=Q[I[(0,0,1)],I[(1,0,1)]]
# Independent reference tick hazard mu=1 (held same in both laws).
s=I[(0,0,0)]
mu=S.Rational(1)
P_ref=mu/(mu+L[s,s]-Q[s,s])
P_ref_prime=mu/(mu+Lprime[s,s]-Qprime[s,s])
assert P_ref==S.Rational(1,5)
assert P_ref_prime==S.Rational(1,9)
assert P_ref-P_ref_prime==S.Rational(4,45)
# POSITIVE exact inversion: if all physical clock-indexed full-state
# transition K is accessible AND the physical clock update R is known,
# R is invertible and K is too. Then H=Lambda^-1 Q is identified, but
# every positive row scalar lambda_i stays undetermined.
H=S.eye(n)-R*K.inv()
assert H==L.inv()*Q
assert H==Lprime.inv()*Qprime
# A second independently calibrated physical reference channel, mu=1 at
# each prepared microstate, yields first *reference* win probability
# q_i=mu/(mu+lambda_i+sum_{j!=i}Q_ij). Then recover lambda_i in units mu.
for Qj,Lj in ((Q,L),(Qprime,Lprime)):
    rest=[]
    for i in range(n):
        qref=S.Rational(1)/(S.Rational(1)+Lj[i,i]-Qj[i,i])
        lambda_recovered=(1/qref-1)/(1-H[i,i])
        assert lambda_recovered==Lj[i,i]
        rest.append(lambda_recovered)
    recovered_L=S.diag(*rest)
    assert recovered_L*H==Qj
# A physically independent relative reference, not universal absolute time,
# removes statewise clock co-scaling when it physically reaches EACH state.
# FISHER access: for log c_i the self-clock tick-indexed process is
# strictly insensitive; its full likelihood score is zero for all data.
# When an independently ticking physical reference mu=1 is added,
# a prepared state-i race yields Bernoulli p_i in (0,1):
# I_i[log c_i]=p_i*(1-p_i)>0, so all 8 directions become detectable
# IF all 8 actual states and reference ports are preparable.
all_fisher=[]
for i in range(n):
    mu=S.Rational(1)
    qi=mu/(mu+Lprime[i,i]-Qprime[i,i])
    fi=qi*(1-qi)
    assert 0<fi<=S.Rational(1,4)
    all_fisher.append(fi)
assert len(all_fisher)==8 and all(t>0 for t in all_fisher)
# Test full tracked state response after n clock ticks. all 8 starts
v=S.eye(n);count=0
for k in range(1,9):
  v=v*K
  alt=Kprime**k
  assert v==alt
  count+=n*n
  print("PASS",k,"clock events, all",n*n,"full-state conditional transitions",flush=True)
out={"status":["REP","DER","DEM","NEG","OPEN"],
 "theorem":"Given finite CTMC Q with physical state-dependent clock hazards Lambda>0 and clock-triggered physical update R, K=(Lambda-Q)^-1 Lambda R. Any positive diagonal D yields Q'=D Q,Lambda'=D Lambda,R'=R and K'=K; hence ALL fully joint tick-indexed state trajectories are identical, not just one-bit marginals.",
 "proof":"Lambda'-Q'=D(Lambda-Q); (D A)^-1 D=A^-1, hence (Lambda'-Q')^-1 Lambda' R=(Lambda-Q)^-1Lambda R.",
 "independent_witness":"An independent reference clock mu held fixed physically has first-event reference P=mu/(mu+lambda_i+exitQ_i), which changes under D. At state 000, P_ref=1/5 vs P_ref_prime=1/9 (4/45 difference).",
 "positive_exact_inverse":"If the physical clock-induced state kernel R is known and invertible and the full joint tick-step kernel K is physically identifiable, H=I-R*K^-1=Lambda^-1*Q. Separate relative reference hazard mu_i at every state gives qref_i=mu_i/[mu_i+Lambda_i-Q_ii], hence Lambda_i=mu_i*(1/qref_i-1)/(1-H_ii), Q=Lambda*H. Thus full microkinetics is identified in physical reference-clock units after a NEW actual comparison regime.",
 "fisher_clock_gauge":"All 8 log state-dependent time-scale directions are exact likelihood null directions for any number of self-clock-indexed full-state records. Conditional on physically preparing each of 8 states and an independent reference hazard 1, Bernoulli clock-vs-all-event race has I_i(log c_i)=q_i(1-q_i)>0, giving full 8/8 Fisher rank for these gauge directions.",
 "independent_reference_fisher_positive_exact":[str(x) for x in all_fisher],
 "inverse_verified_all_8_states_both_laws":True,
 "states":[list(s) for s in states],
 "rate_factors":[str(t) for t in factors],
 "base_non_clock_Q":[[str(Q[i,j]) for j in range(n)]for i in range(n)],
 "clock_hazards":[str(z)for z in lambdas],
 "tick_clock_update":[[str(R[i,j]) for j in range(n)]for i in range(n)],
 "actual_tick_kernel":[[str(K[i,j]) for j in range(n)]for i in range(n)],
 "checks":dict(all_8_state_initials=True,all_8_state_clock_event_transitions=True,
   number_of_exact_individual_multi_tick_transition_checks=count,
   source_meter_witness_clock_reciprocal=True),
 "limitations":["Mathematical CTMC with chosen 8 binary states, clock rate and stochastic measure; not generated from ontology or actual GR/quantum.",
  "Ticked full state is an analyst-defined maximal observational bound; a physical participant would need actual prep, access, stable clock register and writable source meter.",
  "All tick-induced updates R are selected and assumed free of physical resource cost; they cannot be declared thermodynamically free.",
  "This is an operational equivalence for a SPECIFIC physical protocol, not equivalence of all actual physical processes; an independent reference distinguishes.",
  "Statewise rate scaling may alter continuous-time equilibrium and thermodynamic ensemble; it does not preserve any previously derived universal action absent a proof.",
  "The result does not generate numerical kinetic laws, Boltzmann constant, universal time, 3+1 spacetime, Born or SM."]}
path=Path(__file__).with_name("2026_10_28_selfclock_statewise_gauge_results.json")
path.write_text(json.dumps(out,indent=2,ensure_ascii=False))
print("PASS fully coupled 8-state and physical clock backreaction; exact K gauge equality; reference delta",P_ref-P_ref_prime,flush=True)
print("SAVED",path)
