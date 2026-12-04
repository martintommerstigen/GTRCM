#!/usr/bin/env python3
"""Conditional correction gate: preserve slow evidence except when rapid evidence contradicts it.
Synthetic noisy observations, no oracle signal that a rule changed.
"""
from pathlib import Path
import json,time
import numpy as np
import jax,jax.numpy as jnp
from jax import lax
from functools import partial
N=4096;K=32;T=180;NOISE=0.18
Q=jnp.asarray([0.72/8]*8+[0.16/8]*8+[0.12/16]*16,jnp.float32)
THRESHOLDS=jnp.asarray([0.9,1.3,1.7,2.0],jnp.float32)
NAMES=["cumulative","fixed_decay_080","last_only"]+["disagreement_reset_%.1f"%v for v in [0.9,1.3,1.7,2.0]]
ROOT=Path(__file__).resolve().parent
@partial(jax.jit,static_argnames=('drift','flip_step'))
def simulate(key,drift=False,flip_step=130):
    a,b,c=jax.random.split(key,3)
    labels=jnp.where(jax.random.bernoulli(a,0.5,(N,K)),1.,-1.)
    events=jax.random.categorical(b,jnp.log(Q),shape=(N,T))
    noisy=jax.random.bernoulli(c,NOISE,(N,T))
    ys=jnp.take_along_axis(labels,events,axis=1)
    if drift:
        ys=jnp.where((jnp.arange(T)[None,:]>=flip_step)&(events<8),-ys,ys)
        target=jnp.where(jnp.arange(K)[None,:]<8,-labels,labels)
    else:target=labels
    obs=jnp.where(noisy,-ys,ys)
    def step(state,inp):
        votes,fast=state
        key,y=inp
        mask=jax.nn.one_hot(key,K,dtype=jnp.bool_)
        fresh_fast=jnp.where(mask,0.65*fast+y[:,None],fast)
        proposal=0.99*votes[3:,:,:]+y[None,:,None]
        flip=(proposal*fresh_fast[None,:,:]<0)&(jnp.abs(fresh_fast)[None,:,:]>THRESHOLDS[:,None,None])
        reset=jnp.where(flip,fresh_fast[None,:,:],proposal)
        d0=votes[0]+y[:,None]
        d1=0.8*votes[1]+y[:,None]
        d2=jnp.broadcast_to(y[:,None],votes[2].shape)
        target_votes=jnp.concatenate([d0[None,:,:],d1[None,:,:],d2[None,:,:],reset],axis=0)
        new_votes=jnp.where(mask[None,:,:],target_votes,votes)
        return (new_votes,fresh_fast),None
    initial=(jnp.zeros((len(NAMES),N,K)),jnp.zeros((N,K)))
    (v,_),_=lax.scan(step,initial,(events.T,obs.T))
    guess=jnp.where(v>=0,1.,-1.)
    is_right=(guess==target[None,:,:]).astype(jnp.float32)
    global_score=jnp.mean(jnp.sum(is_right*Q[None,None,:],axis=2),axis=1)
    changed_score=jnp.mean(is_right[:,:,:8],axis=(1,2))
    stable_score=jnp.mean(is_right[:,:,8:],axis=(1,2))
    return global_score,changed_score,stable_score
def main():
    t=time.perf_counter();print("DEVICE",jax.devices(),flush=True)
    results={}
    for case,drift,flip in [("stable",False,130),("early",True,100),("medium",True,130),("late",True,155)]:
        for cohort,offset,S in [("exploration",0,3),("independent_holdout",100,6)]:
            scores=[];sub=[];remain=[]
            for seed in range(S):
                a,b,c=simulate(jax.random.PRNGKey(offset+seed+1419),drift,flip)
                scores.append(np.asarray(a));sub.append(np.asarray(b));remain.append(np.asarray(c))
            x=np.stack(scores); cx=np.stack(sub); sx=np.stack(remain)
            result={name:{"overall":float(x[:,i].mean()),"changed_keys":float(cx[:,i].mean()),
                        "unchanged_keys":float(sx[:,i].mean()),
                        "replicate":x[:,i].tolist()} for i,name in enumerate(NAMES)}
            results[case+"_"+cohort]=result
            print(case,cohort,[(name,round(result[name]["overall"],4))for name in NAMES],flush=True)
    result={"test":"conditional memory correction without change oracle",
      "assumptions":{"T":T,"subjects_per_seed":N,"K":K,"noise":NOISE,
                    "candidate_rules":NAMES,"fast_trace_decay":0.65,
                    "late_change_has_fewer_followup_experiences":True,
                    "fixed_candidate_thresholds_all_reported":True},
      "results":results,"seconds":time.perf_counter()-t}
    path=ROOT/"disagreement_gate_result.json"
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print("SAVED",path,"seconds",round(result["seconds"],2),flush=True)
if __name__=="__main__":main()
