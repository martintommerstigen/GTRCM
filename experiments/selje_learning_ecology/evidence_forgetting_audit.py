#!/usr/bin/env python3
"""Forgetting obsolete evidence while preserving useful stable knowledge.
All outcomes are synthetic; evidence update rule is assumed, not inferred from GTRCM.
"""
from pathlib import Path
import json,time
import numpy as np
import jax,jax.numpy as jnp
from jax import lax
ROOT=Path(__file__).resolve().parent
N=4096;K=32;T=180;SEEDS=6
NOISE=0.18
Q=jnp.asarray([0.72/8]*8+[0.16/8]*8+[0.12/16]*16,dtype=jnp.float32)
# These different evidence retention factors have a memory interpretation.
DECAY=jnp.asarray([1.0,0.99,0.93,0.80,0.50,0.0],dtype=jnp.float32)
names=["no_decay","very_slow_099","slow_093","moderate_080","fast_050","last_observation_only"]
from functools import partial
@partial(jax.jit,static_argnames=("drift","flip_step"))
def run(key,drift=False,flip_step=130):
    ka,kb,kc=jax.random.split(key,3)
    real=jnp.where(jax.random.bernoulli(ka,0.5,(N,K)),1.0,-1.0)
    events=jax.random.categorical(kb,jnp.log(Q),shape=(N,T))
    coin=jax.random.bernoulli(kc,NOISE,(N,T))
    stage= jnp.where((jnp.arange(T)[None,:]>=flip_step)&(events<8),-1.0,1.0) if drift else jnp.ones((N,T),dtype=jnp.float32)
    ys=jnp.take_along_axis(real,events,axis=1)*stage
    observations=jnp.where(coin,-ys,ys)
    def update(v,inp):
        k,y=inp
        m=jax.nn.one_hot(k,K,dtype=jnp.float32)
        v=jnp.where(m[None,:,:]>0,
             DECAY[:,None,None]*v+y[None,:,None]*m[None,:,:],v)
        return v,None
    v0=jnp.zeros((len(names),N,K),jnp.float32)
    votes,_=lax.scan(update,v0,(events.T,observations.T))
    target=jnp.where(jnp.arange(K)[None,:]<8,-real,real) if drift else real
    predictions=jnp.where(votes>=0,1.0,-1.0)
    # Unknown context has prior plus, but most context keys observed.
    good=jnp.asarray(predictions==target[None,:,:],dtype=jnp.float32)
    score=jnp.mean(jnp.sum(good*Q[None,None,:],axis=2),axis=1)
    main_score=jnp.mean(good[:,:,:8],axis=(1,2))
    tail_score=jnp.mean(good[:,:,8:],axis=(1,2))
    # Ensure accumulator not secretly using prediction-phase truth for update.
    return score,main_score,tail_score
def main():
    start=time.perf_counter()
    print("DEVICE",jax.devices(),"subjects_per_seed",N,flush=True)
    data={"experiment":"Retention strength versus noise and changing operative consequences",
      "scope":"synthetic binary-label task, no identity or phenomenal metric",
      "parameters":{"subjects_per_seed":N,"seeds":SEEDS,"events":T,"context_count":K,
      "label_noise":NOISE,"decays":[float(v) for v in DECAY],
      "flip_keys":"0..7","flip_times":[100,130,155],
      "explanatory_note":"all slots available; no cache eviction; tests stability/plasticity only"},
      "results":{}}
    for case,drift,flip in [("stable",False,130),("early_change",True,100),("medium_change",True,130),("late_change",True,155)]:
        scores=[];cs=[];es=[]
        for seed in range(SEEDS):
            a,b,c=run(jax.random.PRNGKey(seed+521),drift,flip)
            scores.append(np.asarray(a));cs.append(np.asarray(b));es.append(np.asarray(c))
        av=np.stack(scores); core=np.stack(cs); tail=np.stack(es)
        data["results"][case]={
         name:{"accuracy":float(av[:,i].mean()),
           "seed_sd":float(av[:,i].std(ddof=1)),
           "changed_group_accuracy":float(core[:,i].mean()),
           "unchanged_group_accuracy":float(tail[:,i].mean()),
           "seed_scores":[float(x) for x in av[:,i]]}for i,name in enumerate(names)}
        print(case,[(n,round(data["results"][case][n]["accuracy"],4)) for n in names],flush=True)
    data["runtime_seconds"]=time.perf_counter()-start
    p=ROOT/"evidence_forgetting_result.json"
    p.write_text(json.dumps(data,ensure_ascii=False,indent=2))
    print("SAVED",p,"seconds",round(data["runtime_seconds"],2),flush=True)
if __name__=="__main__":main()
