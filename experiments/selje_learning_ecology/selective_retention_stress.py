#!/usr/bin/env python3
"""Synthetic bounded-memory audit on Greg GPU.
Question: Which past differences should an internal agent retain when relevant
future continuations are unknowable? NOT a phenomenal-consciousness experiment.
No actual Rolf text/person simulations; no modifications outside this experiment dir.
"""
import json, time
from pathlib import Path
import numpy as np
import jax
import jax.numpy as jnp
from jax import lax
ROOT=Path(__file__).resolve().parent
N=2048
K=32
T=160
SLOTS=32
P=6
SEEDS=5
NOISE=0.12
BUDGET=8
NAMES=["recency_LRU_8","frequency_LFU_8","high_consequence_8",
       "balanced_retention_8","random_reservoir_8","full_observed_32"]
CAPACITIES=jnp.asarray([8,8,8,8,8,32])
IS_VALID=jnp.arange(SLOTS)[None,None,:] < CAPACITIES[:,None,None]
QUERY={
 "routine":{"frequent":0.83,"consequential":0.06,"distractor":0.11},
 "rare_consequences":{"frequent":0.12,"consequential":0.70,"distractor":0.18},
 "unexpected_distractor":{"frequent":0.12,"consequential":0.08,"distractor":0.80},
 "balanced":{"frequent":0.25,"consequential":0.25,"distractor":0.50},
}
BASE=jnp.asarray([0.70/8]*8+[0.12/8]*8+[0.18/16]*16,dtype=jnp.float32)
COST=jnp.asarray([1.0]*8+[8.0]*8+[1.0]*16,dtype=jnp.float32)
def qs(spec):
    return np.asarray([spec["frequent"]/8]*8+
                      [spec["consequential"]/8]*8+
                      [spec["distractor"]/16]*16,np.float64)
from functools import partial
@partial(jax.jit,static_argnames=('drift',))
def simulate(key,drift=False):
    key_tasks,key_events,key_noise,key_rand,key_slot=jax.random.split(key,5)
    truth=jnp.where(jax.random.bernoulli(key_tasks,0.5,(N,K)),1.0,-1.0)
    # Both futures use precisely the SAME stream, but have different future query weights.
    events=jax.random.categorical(key_events,jnp.log(BASE),shape=(N,T))
    coin=jax.random.bernoulli(key_noise,NOISE,(N,T))
    event_truth=jnp.take_along_axis(truth,events,axis=1)
    if drift:
        event_truth=jnp.where((jnp.arange(T)[None,:]>=T//2)&(events<4),-event_truth,event_truth)
        latest_truth=jnp.where(jnp.arange(K)[None,:]<4,-truth,truth)
    else:
        latest_truth=truth
    response=jnp.where(coin,-event_truth,event_truth)
    uniforms=jax.random.uniform(key_rand,(N,T))
    slots=jax.random.randint(key_slot,(N,T),0,8)
    keys=jnp.full((P,N,SLOTS),-1,dtype=jnp.int32)
    votes=jnp.zeros((P,N,SLOTS),dtype=jnp.float32)
    counts=jnp.zeros((P,N,SLOTS),dtype=jnp.float32)
    last=jnp.full((P,N,SLOTS),-1e4,dtype=jnp.float32)
    policy_id=jnp.arange(P,dtype=jnp.int32)[:,None,None]
    def update(state,inputs):
        keys,votes,counts,last=state
        t,k,y,rand_u,rand_slot=inputs
        has_match=(keys==k[None,:,None]) & IS_VALID
        exists=jnp.any(has_match,axis=2)
        midx=jnp.argmax(has_match,axis=2)
        empty=(keys<0)&IS_VALID
        has_empty=jnp.any(empty,axis=2)
        empty_idx=jnp.argmax(empty,axis=2)
        kcost=COST[jnp.maximum(keys,0)]
        kcost=jnp.where(keys>=0,kcost,0.0)
        new_cost=COST[k]
        age=jnp.maximum(jnp.float32(t)-last,0)
        scores_lru=last-jnp.float32(t)
        scores_lfu=counts
        scores_cost=kcost
        scores_mix=1.2*jnp.log1p(counts)+0.65*jnp.log(jnp.maximum(kcost,1.0))-0.05*age
        s=jnp.where(policy_id==0,scores_lru,
            jnp.where(policy_id==1,scores_lfu,
            jnp.where(policy_id==2,scores_cost,
            jnp.where(policy_id==3,scores_mix,
            jnp.where(policy_id==4,jnp.zeros_like(scores_lru),scores_lru)))))
        s=jnp.where(IS_VALID,s,1e8)
        eject=jnp.argmin(s,axis=2)
        low=jnp.min(s,axis=2)
        candidate=jnp.where(jnp.arange(P)[:,None]==0,0.,
                  jnp.where(jnp.arange(P)[:,None]==1,1.,
                  jnp.where(jnp.arange(P)[:,None]==2,new_cost[None,:],
                  jnp.where(jnp.arange(P)[:,None]==3,
                      1.2*jnp.log(2.0)+0.65*jnp.log(new_cost[None,:]),
                      0.))))
        allowed=(candidate >= low)
        is_rand=jnp.arange(P)[:,None]==4
        # B/(t+1) reservoir sample is an event reservoir with reinforced repeats.
        random_accept=(rand_u[None,:] < (BUDGET/jnp.maximum(jnp.float32(t+1),1.0)))
        allowed=jnp.where(is_rand,random_accept,allowed)
        eject=jnp.where(is_rand,rand_slot[None,:],eject)
        dest=jnp.where(exists,midx,jnp.where(has_empty,empty_idx,eject))
        add=exists | has_empty | allowed
        mask=jax.nn.one_hot(dest,SLOTS,dtype=jnp.bool_) & add[...,None]
        prior=jnp.take_along_axis(votes,dest[...,None],axis=2)[...,0]
        nprev=jnp.take_along_axis(counts,dest[...,None],axis=2)[...,0]
        # Forget part of old evidence to keep the stored assessment correctable.
        target_vote=jnp.where(exists,0.78*prior+y[None,:],y[None,:])
        target_count=jnp.where(exists,nprev+1.0,1.0)
        keys=jnp.where(mask,k[None,:,None],keys)
        votes=jnp.where(mask,target_vote[...,None],votes)
        counts=jnp.where(mask,target_count[...,None],counts)
        last=jnp.where(mask,jnp.float32(t),last)
        return (keys,votes,counts,last),None
    scan_inputs=(jnp.arange(T,dtype=jnp.int32),events.T,response.T,uniforms.T,slots.T)
    (keys,votes,counts,last),_=lax.scan(update,(keys,votes,counts,last),scan_inputs)
    match=keys[:,:,:,None]==jnp.arange(K)[None,None,None,:]
    visible=jnp.any(match,axis=2)
    retrieved=jnp.sum(jnp.where(match,votes[:,:,:,None],0.0),axis=2)
    guess=jnp.where(visible,jnp.where(retrieved>=0,1.0,-1.0),1.0)
    correctness=(guess==latest_truth[None,:,:]).astype(jnp.float32)
    coverage=jnp.mean(visible,axis=1)
    retained_keys=jnp.sum(visible,axis=2)
    return correctness, coverage,retained_keys
def main():
    t=time.perf_counter()
    print("GPU_DEVICE",jax.devices(),"agents/seed",N,"seeds",SEEDS,flush=True)
    d={"experiment":"bounded episodic selection and unpredicted twin futures",
       "parameters":{"N":N,"seeds":SEEDS,"T":T,"K":K,"budget":BUDGET,
         "observational_noise":NOISE,
         "training_distribution":{"frequent":0.70,"consequential":0.12,"distractor":0.18},
         "policies":NAMES,
         "constraints":"importance tag is observed cost, NOT future relevance oracle; same observed histories tested against twin futures"},
        "results":{}}
    for drift in [False,True]:
        scores={name:[] for name in QUERY}
        risk={name:[] for name in QUERY}
        covered=[]
        group_cov=[]
        for si in range(SEEDS):
            corr,vis,nkeys=simulate(jax.random.PRNGKey(54781+si),drift)
            corr=np.asarray(corr)
            vis=np.asarray(vis)
            covered.append(np.asarray(nkeys).mean(axis=1))
            group_cov.append(np.stack([vis[:,:8].mean(axis=1),vis[:,8:16].mean(axis=1),vis[:,16:].mean(axis=1)],axis=-1))
            for name,spec in QUERY.items():
                q=qs(spec)
                acc=(corr*q[None,None,:]).sum(axis=-1).mean(axis=1)
                weights=q*np.array(COST)
                weights/=weights.sum()
                weighted=(corr*weights[None,None,:]).sum(axis=-1).mean(axis=1)
                scores[name].append(acc)
                risk[name].append(weighted)
        record={"regime":"four frequent labels reverse after encounter 80" if drift else "stable response laws",
           "coverage_by_group":np.mean(group_cov,axis=0).tolist(),
           "unique_retained_keys_avg":np.mean(covered,axis=0).tolist(),
           "futures":{}}
        for future in QUERY:
            A=np.stack(scores[future])
            W=np.stack(risk[future])
            record["futures"][future]={name:{
                "accuracy":float(A[:,i].mean()),"seed_sd":float(A[:,i].std(ddof=1)),
                "weighted_accuracy":float(W[:,i].mean()),
                "seed_accuracy":[float(v) for v in A[:,i]]
            } for i,name in enumerate(NAMES)}
        d["results"]["drift" if drift else "stable"]=record
        print("REGIME",record["regime"],flush=True)
        for future in ["routine","rare_consequences","unexpected_distractor"]:
            v=record["futures"][future]
            print(" ",future,[(name,round(v[name]["accuracy"],4),round(v[name]["weighted_accuracy"],4)) for name in NAMES],flush=True)
    d["runtime_seconds"]=time.perf_counter()-t
    (ROOT/"selective_retention_result.json").write_text(json.dumps(d,ensure_ascii=False,indent=2))
    print("SAVED",ROOT/"selective_retention_result.json","seconds",round(d["runtime_seconds"],2),flush=True)
if __name__=="__main__":main()
