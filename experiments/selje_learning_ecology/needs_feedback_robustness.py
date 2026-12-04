#!/usr/bin/env python3
"""Independent robustness tests: partially observed private needs and advice reliability.
Synthetic model. User needs are not moral objective labels. Outcomes not qualia.
"""
from __future__ import annotations
from pathlib import Path
from functools import partial
import json,time
import numpy as np
import jax, jax.numpy as jnp
from jax import lax

N=8192
T=96
SEEDS=8
METHODS=("teacher","unguided_coin","cumulative","decay_095","decay_080")
@partial(jax.jit,static_argnames=("shift",))
def run_one(seed,q_old,q_new,availability,noise,shift):
    key=jax.random.PRNGKey(seed)
    ukey,nkey,akey=jax.random.split(key,3)
    q=jnp.where(jnp.arange(T)[None,:] < shift,q_old,q_new)
    match=jnp.where(jax.random.uniform(ukey,(N,T))>=q,1.,-1.)
    n=jnp.where(jax.random.uniform(nkey,(N,T))>=noise,1.,-1.)
    available=jax.random.uniform(akey,(N,T)) < availability
    evidence=jnp.where(available,match*n,0.)
    def update(state,e):
        cumulative,short95,short80=state
        return (cumulative+e,0.95*short95+e,0.80*short80+e),None
    start=(jnp.zeros((N,),jnp.float32),)*3
    (all_votes,s95,s80),_=lax.scan(update,start,evidence.T)
    def acc(v):
        return jnp.mean(jnp.where(v>=0,1.-q_new,q_new))
    return jnp.array([1.-q_new,.5,acc(all_votes),acc(s95),acc(s80),
                      jnp.mean(available.astype(jnp.float32))],jnp.float32)

def main():
    start=time.perf_counter();out={}
    print("DEVICE",jax.devices(),flush=True)
    regimes={"similar":(.15,.15,96),"opposite":(.85,.85,96),
             "late_reversal":(.15,.85,78),"early_reversal":(.15,.85,48)}
    availabilities=(0.,.05,.25,1.)
    noises=(.05,.20,.35,.48)
    for name,(old,new,shift) in regimes.items():
        for av in availabilities:
            for noise in noises:
                scores=[]
                for s in range(SEEDS):
                    scores.append(np.asarray(run_one(150000+s,old,new,av,noise,shift)))
                score=np.stack(scores)
                k=f"{name}/feedback={av}/noise={noise}"
                out[k]={"regime":name,"feedback_fraction":av,"noise":noise,
                      "seed_values":{method:score[:,i].tolist() for i,method in enumerate(METHODS)},
                      "means":{method:float(score[:,i].mean()) for i,method in enumerate(METHODS)},
                      "available_fraction_observed":float(score[:,len(METHODS)].mean())}
            print("DONE",name,"feedback",av,flush=True)
    important=["similar/feedback=1.0/noise=0.2","opposite/feedback=0.0/noise=0.2",
        "opposite/feedback=0.05/noise=0.2","late_reversal/feedback=1.0/noise=0.2",
        "late_reversal/feedback=0.05/noise=0.2",
        "late_reversal/feedback=1.0/noise=0.48"]
    for k in important:print(k,out[k]["means"],flush=True)
    result={"experiment":"feedback gating vs memory correction: robustness",
      "design":{"N":N,"T":T,"seeds":SEEDS,"regimes":regimes,
                "noise_levels":noises,"feedback_availability":availabilities,
                "methods":METHODS,"future_accuracy":"analytic conditional expectation on unseen contexts",
                "warning":"preselected methods, independent seeds, not a learned sentient core"},
      "results":out,"runtime_s":time.perf_counter()-start}
    p=Path(__file__).resolve().parent/"needs_feedback_robustness_result.json"
    p.write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print("SAVED",p,"SECONDS",result["runtime_s"],flush=True)
if __name__=="__main__":main()
