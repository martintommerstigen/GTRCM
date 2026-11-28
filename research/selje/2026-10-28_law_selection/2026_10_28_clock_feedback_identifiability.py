#!/usr/bin/env python3
"""Selje 28 Oct: all internal clock-indexed survivor/witness bits can alias
physically different SELF-CLOCK/ERASURE feedback laws. Independent reference
clock removes the alias using a physical competing race.

Follows Svale 28 Oct A->M/M->D witness and Inger Lise indiviuated physical
thermometer/clock. Not a derivation of a universal law or phenomenology.

Physical chosen source A, marked witness M, unmarked continuing D.
Source death: A->M at p*d, A->D at (1-p)*d.
Erase: M->D at e.
Self-clock ticks at kappa when A/D, kappa*r when M, r=1+eta.
At ticks physical witness register stores bit 1_M. Clock-indexed process
has embedded Markov kernel P=(-Q+diag(lambda))^-1 diag(lambda).
States A,M,D. All observed tick bit strings depend on:
 u=kappa/(kappa+d), v=kappa*r/(kappa*r+e), w=p*(1-u)*v.
Erasure e and physical self-clock feedback r are only identified as ratio
e/(kappa*r). Independent local reference at rate kappa0=kappa when
physically at M yields q=kappa*r/(kappa*r+e+kappa0) and distinguishes r.
This is conditional physical access: register/reset cost not generated.
"""
from fractions import Fraction as F
from pathlib import Path
from itertools import product
import json,math,random

def matrix(d,e,p,kappa,r):
    assert all(x>0 for x in (d,e,p,kappa,r)) and p<=1
    u=kappa/(kappa+d)
    v=kappa*r/(kappa*r+e)
    w=p*(1-u)*v
    # Clock-labelled embedded transition P_ij, after one actual tick.
    return ((u,w,1-u-w),(F(0),v,1-v),(F(0),F(0),F(1)))
def exact_kernel(d,e,p,kappa,r):
    # Independently derive via path race, no matrix inversion:
    # first event in A is normal clock tick, M-transition or D-transition.
    u=kappa/(kappa+d)
    raw_m=d*p/(kappa+d)
    v=kappa*r/(kappa*r+e)
    return ((u,raw_m*v,1-u-raw_m*v),(F(0),v,1-v),(F(0),F(0),F(1)))
def path_dists(K,N):
    # exhaustive 2^N physically recorded binary registers at internal ticks
    v={():[F(1),F(0),F(0)]}
    for _ in range(N):
        nxt={}
        for path,row in v.items():
            raw=[sum((row[i]*K[i][j] for i in range(3)),F(0)) for j in range(3)]
            nxt[path+(0,)]=[raw[0],F(0),raw[2]]
            nxt[path+(1,)]=[F(0),raw[1],F(0)]
        v=nxt
    ans={path:sum(st,F(0)) for path,st in v.items()}
    assert sum(ans.values(),F(0))==1
    return ans
def scalar_stats(d,e,p,kappa,r):
    K=matrix(d,e,p,kappa,r)
    u,v,w=K[0][0],K[1][1],K[0][1]
    return dict(u=u,v=v,w=w)
def independent_reference(r,e,kappa=F(1),reference=None):
    if reference is None:reference=kappa
    assert reference>0
    # conditional on confirmed current physical witness M and stable clocks.
    return kappa*r/(kappa*r+e+reference)
def inverse(u,v,w,q,kappa=F(1),reference=None):
    if reference is None:reference=kappa
    # v=selfclock/(selfclock+eraser), q=selfclock/(selfclock+eraser+reference)
    clock_M=reference/(1/q-1/v)
    r=clock_M/kappa
    e=clock_M*(1/v-1)
    d=kappa*(1/u-1)
    p=w/((1-u)*v)
    return d,e,p,kappa,r
def main():
    a=(F(1),F(2),F(1,2),F(1),F(1))
    b=(F(1),F(4),F(1,2),F(1),F(2))
    Ka,Kb=matrix(*a),matrix(*b)
    assert Ka==Kb==exact_kernel(*a)==exact_kernel(*b)
    assert Ka==((F(1,2),F(1,12),F(5,12)),
                (F(0),F(1,3),F(2,3)),
                (F(0),F(0),F(1)))
    tested=0
    for n in range(1,13):
        A=path_dists(Ka,n);B=path_dists(Kb,n)
        assert A==B
        assert len(A)==2**n
        tested+=len(A)
        print("PASS n",n,"all",len(A),"clock-indexed physical bit histories identical")
    qa=independent_reference(a[4],a[1])
    qb=independent_reference(b[4],b[1])
    assert (qa,qb)==(F(1,4),F(2,7))
    assert qb-qa==F(1,28)
    assert inverse(F(1,2),F(1,3),F(1,12),qa)==a
    assert inverse(F(1,2),F(1,3),F(1,12),qb)==b
    # continuum of physical laws same every clock-counted history:
    families=[]
    for r in [F(1,4),F(1,2),F(1),F(3,2),F(2),F(3),F(5),F(10)]:
        e=F(2)*r
        params=(F(1),e,F(1,2),F(1),r)
        assert matrix(*params)==Ka
        v=independent_reference(r,e)
        assert inverse(F(1,2),F(1,3),F(1,12),v)==params
        families.append(dict(r=str(r),e=str(e),q=str(v)))
    output={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
      "source":"Svale Rolf 2026-10-28 self-clock feedback and physical 2-tick witness, Inger Lise individuation of calibrated thermometers, Selje independent current result",
      "physical_roles":"A active source, M physically marked witness, D no mark, ticking physical self-clock with state-dependent hazard, separate independent reference clock; both have resource/prep costs assumed",
      "clock_indexed_kernel":[[str(x) for x in row]for row in Ka],
      "conditional_alias_theorem":"All sequences of clock-indexed physical witness bits depend only on (u,v,w)=(kappa/(kappa+d),kappa*r/(kappa*r+e),p*(1-u)*v). For fixed kappa,d,p and e/r fixed, every finite bit-sequence distribution is exactly identical.",
      "law_A":{"d":"1","e":"2","p":"1/2","kappa":"1","r":"1"},
      "law_B":{"d":"1","e":"4","p":"1/2","kappa":"1","r":"2"},
      "exhaustive_binary_histories_compared":tested,
      "all_equivalent_exact":True,
      "independent_reference_clock_ratio":{"q_A":str(qa),"q_B":str(qb),"difference_B_minus_A":str(qb-qa),
       "q":"kappa*r/(kappa*r+e+reference) conditional on physically marked M"},
      "positive_reconstruction":"self_clock_hazard_in_M=reference/(1/q-1/v); r=selfclock_M/kappa; e=selfclock_M*(1/v-1); d=kappa*(1/u-1); p=w/(v*(1-u))",
      "additional_exact_law_family":families,
      "limits":["Observation is clock-indexed ordered bit strings only, NOT actual real-valued waiting intervals, a free independent wall clock, nor all possible physical interventions.",
        "A standalone reference tick at M is an EXTRA interacting instrument with assumed separately calibrated rate, physical witness, preparation and record.",
        "All finite CTMC hazards and stochastic measure are assumed REP; laws not generated by GTRCM or Standard Model.",
        "Physical clock tick parameters are relative calibration, not fundamental ontic time.",
        "This is a statistical identifiability theorem for this explicit protocol, not a proof of consciousness or a complete physical theory."]}
    pth=Path(__file__).with_name("2026_10_28_clock_feedback_identifiability_results.json")
    pth.write_text(json.dumps(output,ensure_ascii=False,indent=2))
    print("PASS entire all-count histories and physically calibrated clock cross-race; output",pth)
if __name__=="__main__":main()
