#!/usr/bin/env python3
"""Selje 2026-10-28: endogenous meter race on Truls's q=2 critical copy-birth.

DO NOT mistake a chosen stochastic race for a physical derivation of rates.
REP: states A -> B; B active: 4 edges of type a -> C, 1 of type b -> F.
C active: 2 edges type a -> D, 1 type b -> F. D regenerates indefinitely.
At B only, an *internal meter event* at hazard mu may first make an
embodied bit M=1 and change later b hazards by factor rho.
Same system now includes the meter and its causal impact, not an oracle.
All rates are assumed; only exact rational consequences are derived.
"""
from fractions import Fraction as Q
from pathlib import Path
import json
import numpy as np
import jax
import jax.numpy as jnp

N=1048576
SEEDS=5
def exact(a,b,mu,rho):
    a,b,mu,rho=map(Q,(a,b,mu,rho))
    base=Q(8)*a*a/((4*a+b)*(2*a+b))
    altered=Q(8)*a*a/((4*a+rho*b)*(2*a+rho*b))
    pm=mu/(4*a+b+mu)
    total=base+pm*(altered-base)
    met_and_D=pm*altered
    # Two terminal observable outcomes: D(F), meter bit m
    return {"without_meter":base,"meter_first_probability":pm,
      "if_meter_first_success":altered,"success":total,
      "meter_and_success":met_and_D,
      "meter_given_success":met_and_D/total if total else None}
@jax.jit
def gpu_trial(key,a,b,mu,rho):
    k1,k2,k3,k4=jax.random.split(key,4)
    u1=jax.random.uniform(k1,(N,),dtype=jnp.float32)
    u2=jax.random.uniform(k2,(N,),dtype=jnp.float32)
    u3=jax.random.uniform(k3,(N,),dtype=jnp.float32)
    u4=jax.random.uniform(k4,(N,),dtype=jnp.float32)
    total=4*a+b+mu
    B_to_C=u1<4*a/total
    B_to_meter=u1>=(4*a+b)/total
    B1_to_C=u2<4*a/(4*a+rho*b)
    C0_to_D=u3<2*a/(2*a+b)
    C1_to_D=u4<2*a/(2*a+rho*b)
    success=(B_to_C&C0_to_D) | (B_to_meter&B1_to_C&C1_to_D)
    return jnp.mean(success.astype(jnp.float32)),jnp.mean(B_to_meter.astype(jnp.float32)),jnp.mean((success&B_to_meter).astype(jnp.float32))
def s(q):return (str(q),float(q)) if q is not None else (None,None)
def main():
    cases=[]
    print("DEVICE",jax.devices(),flush=True)
    for a,b in [(1,1),(2,1)]:
      for mu in [0,.5,3,10]:
       for rho in [.5,1,2]:
        result=exact(str(a),str(b),str(mu),str(rho))
        seed_scores=[]
        for seed in range(SEEDS):
            r=gpu_trial(jax.random.PRNGKey(8570+seed),float(a),float(b),float(mu),float(rho))
            seed_scores.append(np.array([float(x)for x in r]))
        arr=np.stack(seed_scores)
        for i,k in enumerate(("success","meter_first_probability","meter_and_success")):
            assert abs(float(result[k])-arr[:,i].mean())<.0025,(a,b,mu,rho,k,arr[:,i].mean(),result[k])
        cases.append({"a":a,"b":b,"mu":mu,"rho":rho,
          "formula":{"without_meter":s(result["without_meter"]),
                     "meter_first":s(result["meter_first_probability"]),
                     "if_meter_first_success":s(result["if_meter_first_success"]),
                     "success":s(result["success"]),
                     "joint_meter_success":s(result["meter_and_success"]),
                     "meter_conditioned_on_success":s(result["meter_given_success"])},
          "gpu_seed_results":arr.tolist(),
          "gpu_mean":arr.mean(axis=0).tolist(),
          "gpu_seed_sd":arr.std(axis=0,ddof=1).tolist()})
        print("PASS",a,b,mu,rho,"prob",round(float(result["success"]),8),
              "meter_given_success",round(float(result["meter_given_success"]),8),flush=True)
    # Exact special-case checks of inherited q=2 U/port laws
    u=exact(1,1,0,1);port=exact(2,1,0,1)
    assert u["success"]==Q(8,15) and port["success"]==Q(32,45)
    ex=exact(1,1,3,2)
    assert ex["success"]==Q(11,24)
    assert ex["meter_given_success"]==Q(3,11)
    independent=exact(1,1,3,1)
    assert independent["success"]==u["success"]
    alt=exact(1,1,3,Q(1,2))
    assert alt["success"]==Q(3,5)
    # Monotonic ordering only within same *chosen* rates.
    for a,b in [(1,1),(2,1)]:
        for rho in [Q(1,2),Q(2)]:
            sequence=[float(exact(a,b,mu,rho)["success"]) for mu in (0,Q(1,2),3,10,100)]
            assert (sequence==sorted(sequence)) if rho<1 else (sequence==sorted(sequence,reverse=True))
    out={
      "experiment":"Truls q2 critical viability with physical finite-rate meter intervention",
      "statuses":["REP","DER","DEM","NEG","OPEN"],
      "source":"Truls q2 critical active classes A/B/C/D/F and local rates; new meter event coupled into transition competition",
      "chosen_microprocess":"B stage races: C at rate 4a, freeze F at b, meter M:0->1 at mu; if meter fires, future freeze-hazards multiply by rho (including B and C).",
      "exact_formula":"s0=8a^2/((4a+b)(2a+b)); s1=8a^2/((4a+rho b)(2a+rho b)); p=mu/(4a+b+mu); P(D)=s0+p(s1-s0); P(M=1|D)=p*s1/P(D)",
      "subjects_per_seed":N,"seeds":SEEDS,"device":str(jax.devices()),
      "cases":cases,
      "tested_identity":{"U_q2":"8/15","P_q2":"32/45","mu3_rho2":"11/24",
          "mu3_rho2_meter_given_survival":"3/11","mu3_rho_half":"3/5",
          "rho1_pure_meter_no_hit_probability_effect":True},
      "caveats":["q, K, edge-class structure, constant exponential rates and detector action rho are all chosen REPRESENTATIONS.",
         "The meter is a physical transition in the chosen model, not an external oracle.",
         "Rate coupling is a physical assumption, not an observed effect of actual measuring devices.",
         "Poisson clocks not derived from local order; no real-world validity.",
         "Detector's resource preparation and readout not fully modeled.",
         "Infinite D continuation holds only within pure copy-birth without the meter modifying D itself.",
         "Nothing here generates GR, Born, dimension or the gauge group."]}
    p=Path(__file__).with_name("truls_embedded_meter_selection_results.json")
    p.write_text(json.dumps(out,ensure_ascii=False,indent=2))
    print("PASSED",len(cases),"parameter settings",len(cases)*SEEDS,"GPU ensembles",flush=True)
    print("SAVED",p,flush=True)
if __name__=="__main__":main()
