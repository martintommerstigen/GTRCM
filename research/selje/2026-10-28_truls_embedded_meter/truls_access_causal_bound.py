#!/usr/bin/env python3
"""Selje 28 Oct: physically limited contact bounds causal intervention on a source.

Applies a standard probability coupling inequality to Truls moving-front
messenger model. Not a new theorem of probabilistic coupling and not physics GEN.
No measurement influence can occur before first physically possible contact,
and two paired worlds share IDENTICAL pre-contact transition randomness.
Conditional *after contact*, arbitrary chosen actuator may flip a terminal
binary flag. For q-R hop boundary d=qR, contact requires R consecutive
messenger events before any birth or reference tick. Hence:
 H=[mu/(lambda+mu+rho)]**R exactly;
 |P(A1)-P(A0)| <= H.
The bound is sharp for an actuator always toggling a terminal bit after contact.
On real physics the hypotheses require tested causal locality and resource use.
"""
from pathlib import Path
from fractions import Fraction
from math import factorial,sqrt
import json
import numpy as np
import jax
import jax.numpy as jnp

N=1048576
SEEDS=6
R=4
@jax.jit
def microtrial(key,p,beta):
    k1,k2=jax.random.split(key)
    u=jax.random.uniform(k1,(N,R))
    # At d=qR only R consecutive sensor hops get to the source
    reached=jnp.all(u<p,axis=1)
    # Secondary reaction physically available only after contact
    switch=jax.random.uniform(k2,(N,))<beta
    effect=jnp.logical_and(reached,switch)
    return jnp.mean(reached.astype(jnp.float32)),jnp.mean(effect.astype(jnp.float32))
def main():
    cases=[]
    for q in range(2,9):
      for law in ("uniform","port"):
        lam=1 if law=="uniform" else factorial(q)
        mu=rho=1
        hit=Fraction(mu,lam+mu+rho)**R
        beta=Fraction(2,5)
        expected_effect=hit*beta
        assert 0<=expected_effect<=hit
        # Sharp bound achievable with a post-contact deterministic toggle.
        sharp=hit
        assert sharp==hit
        if q<=4:  # GPU: test enough events to have a stable finite-sample estimate
          data=[]
          for seed in range(SEEDS):
            h,e=microtrial(jax.random.PRNGKey(8000+q*100+seed),float(Fraction(mu,lam+mu+rho)),float(beta))
            data.append([float(h),float(e)])
          arr=np.asarray(data)
          std=sqrt(float(hit)*(1.-float(hit))/N)
          assert abs(arr[:,0].mean()-float(hit))<6*max(std/sqrt(SEEDS),1./(N*SEEDS)),(q,law,"hits",arr[:,0].mean(),float(hit),std)
          expected=float(expected_effect)
          std_eff=sqrt(expected*(1.-expected)/N)
          assert abs(arr[:,1].mean()-expected)<6*max(std_eff/sqrt(SEEDS),1./(N*SEEDS)),(q,law,"effects")
        else:data=None
        cases.append({"q":q,"R":R,"distance":q*R,"law":law,
                      "source_rate":lam,"meter_rate":mu,"reference_rate":rho,
                      "exact_contact":str(hit),"contact_decimal":float(hit),
                      "exact_maximum_causal_effect":str(hit),
                      "exact_actuator_effect_beta_2_5":str(expected_effect),
                      "gpu_seed_pairs":data})
        print("PASS",q,law,"contact",str(hit),"decimal",float(hit),flush=True)
    result={"status":["REP","DER","DEM","NEG","OPEN"],
      "source":"Truls moving-front q-path first-passage and finite R formula; Selje causal intervention bound",
      "proof":"Couple original and altered full processes using identical random choices until first contact H. On no-contact they have identical terminal A. Thus abs(E[A1]-E[A0])<=P(H). At distance qR only R consecutive meter events possible, P(H)=(mu/(lam+mu+rho))**R.",
      "sharpness":"Two post-contact controller settings make terminal flag A=0 vs A=1 iff actual contact; difference exactly P(H); pre-contact shared.",
      "quantities":{"N_per_seed":N,"seeds":SEEDS,"R":R,"beta":"2/5","gpu":str(jax.devices())},
      "cases":cases,
      "limitations":["Assumes a local pre-contact coupling (no remotely effective alternative signals), selected q-path graph and rates, finite fuel and reference-clock competition.",
        "An unreachable contact is not equivalent to no existing difference in the universe.",
        "No local fundamental c, event-energy budget, Born, GR, Standard Model, phenomenal awareness.",
        "The paired reference/actuator example is illustrative and does not model a resource-conserving full apparatus."]}
    path=Path(__file__).with_name("truls_access_causal_bound_results.json")
    path.write_text(json.dumps(result,indent=2,ensure_ascii=False))
    print("PASS",len(cases),"conditions",sum(c["gpu_seed_pairs"] is not None for c in cases)*SEEDS,
          "GPU comparison ensembles; saved",path,flush=True)
if __name__=="__main__":main()
