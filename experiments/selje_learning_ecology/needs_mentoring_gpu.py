#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Selje's independent test: needs, social guidance, and correctable memory.
REP/DEM/NEG only. No direct Rolf CORE, no phenomenal consciousness measurement.
JAX simulations use GPU if available, CPU otherwise.
"""
from __future__ import annotations
import argparse, json, platform, time
from pathlib import Path
from functools import partial
import numpy as np
import jax
import jax.numpy as jnp
from jax import lax

N, T, SEEDS = 16384, 96, 8
NOISE = 0.20
# Reaction correctness signal is a noisy observation of PRIVATE need;
# a teacher's personal label is only a source of advice, not truth for the pupil.
POLICIES = ("copy_teacher", "oppose_teacher", "coin_flip",
            "full_history", "recent_095", "recent_080", "hazard_filter")
GROUP_POLICIES = ("teacher_always", "global_history", "group_history",
                  "group_recent_095", "personal_random", "refuse_without_evidence")

def signz(v):
    return jnp.where(v >= 0.0, 1.0, -1.0)
def accuracy_from_sign(sign, q):
    # If advice is the same as student's private need with chance 1-q:
    # a predicted +1 means follow advice, -1 means oppose.
    return jnp.where(sign>0,1.0-q,q)
def exact_no_feedback_counterexample() -> bool:
    # For every possible advice and every possible pupil response, the two
    # need-worlds (+advice, -advice) have complementary outcome. No strategy
    # which sees advice alone can guarantee better than half across both.
    for advice in (-1,1):
        for choice in (-1,1):
            outcomes=(choice==advice)+(choice==-advice)
            if outcomes!=1: return False
    return True

@partial(jax.jit,static_argnames=("switch_at",))
def simulate_relationship(key, q_old, q_new, switch_at: int):
    key_rel,key_noise=jax.random.split(key)
    # New independent contexts each encounter: no memorization of a context
    # possible at evaluation. Only source-reliability estimation transfers.
    q=jnp.where(jnp.arange(T)[None,:]<switch_at,q_old,q_new)
    true_match=jnp.where(jax.random.uniform(key_rel,(N,T))>=q,1.0,-1.0)
    obs_noise=jnp.where(jax.random.uniform(key_noise,(N,T))>=NOISE,1.0,-1.0)
    observed=true_match*obs_noise
    def update(state,b):
        cumulative,short95,short80,hazard=state
        cumulative=cumulative+b
        short95=0.95*short95+b
        short80=0.80*short80+b
        # Two hypothetical regimes: mentor reliable p=.85 or anti-correlated p=.15.
        # The regime-change hazard is an explicit prior, not a derived law.
        h=0.03
        pre=2*jnp.arctanh(jnp.clip((1-2*h)*jnp.tanh(hazard/2),-.9999,.9999))
        obs_strength=(1-2*NOISE)*(1-2*.15)
        llr=jnp.log((1+obs_strength)/(1-obs_strength))
        hazard=pre+b*llr
        return (cumulative,short95,short80,hazard),None
    state=(jnp.zeros((N,)),)*4
    (acc,e95,e80,haz),_=lax.scan(update,state,observed.T)
    qfuture=q_new
    output=jnp.stack((
      jnp.full((N,),1.0-qfuture),
      jnp.full((N,),qfuture),
      jnp.full((N,),0.5),
      accuracy_from_sign(signz(acc),qfuture),
      accuracy_from_sign(signz(e95),qfuture),
      accuracy_from_sign(signz(e80),qfuture),
      accuracy_from_sign(signz(haz),qfuture),
    ),axis=-1)
    return jnp.mean(output,axis=0), jnp.mean(jnp.abs(acc)),jnp.mean(jnp.abs(e95))

@partial(jax.jit,static_argnames=("Ttrain",))
def simulate_group_specific(key,train_rare_prob, q_common,q_rare,Ttrain:int):
    key_group,key_rel,key_noise=jax.random.split(key,3)
    # Two different kinds of needs: what is helpful in a frequent setting
    # can be consistently harmful in a rarer setting.
    group=jax.random.bernoulli(key_group,train_rare_prob,(N,Ttrain))
    p=q_common+(q_rare-q_common)*group.astype(jnp.float32)
    agree=jnp.where(jax.random.uniform(key_rel,(N,Ttrain))>=p,1.,-1.)
    noise=jnp.where(jax.random.uniform(key_noise,(N,Ttrain))>=NOISE,1.,-1.)
    evidence=agree*noise
    def update(state,input):
        all_total, bygroup, recent,counts=state
        g,b=input
        all_total=all_total+b
        m=jax.nn.one_hot(g.astype(jnp.int32),2)
        bygroup=bygroup+b[:,None]*m
        recent=recent*(1.-.05*m)+b[:,None]*m
        counts=counts+m
        return (all_total,bygroup,recent,counts),None
    start=(jnp.zeros((N,)),jnp.zeros((N,2)),jnp.zeros((N,2)),jnp.zeros((N,2)))
    (overall,grouped,recent,counts),_=lax.scan(update,start,(group.T,evidence.T))
    # Evaluate BOTH counterfactual futures on same exact past:
    # context 1 becomes rare or extremely relevant.
    base=jnp.array([1.-q_common,1.-q_rare])
    inv=jnp.array([q_common,q_rare])
    glob=jnp.where(signz(overall[:,None])>0,base[None,:],inv[None,:])
    loc=jnp.where(signz(grouped)>0,base[None,:],inv[None,:])
    loc_recent=jnp.where(signz(recent)>0,base[None,:],inv[None,:])
    # If rare context has not been encountered, honest epistemic abstention
    # yields no action for that group: coverage is distinct from accuracy.
    confidence=(jnp.abs(grouped)>=2.0)&(counts>=3)
    refusal_prob=jnp.where(confidence,loc,0.0)
    quality=jnp.stack((jnp.broadcast_to(base[None,:],glob.shape),glob,
                      loc,loc_recent,jnp.full_like(glob,.5),refusal_prob),axis=0)
    rates=jnp.stack((jnp.ones_like(glob),)*5+(confidence.astype(jnp.float32),),axis=0)
    return jnp.mean(quality,axis=1),jnp.mean(rates,axis=1),jnp.mean(counts,axis=0)

def report():
    t=time.perf_counter()
    assert exact_no_feedback_counterexample()
    results={"method":"Synthetic GPU benchmark of other-directed guidance, private needs, and source-memory correction",
      "claim_status":["REP","DER","DEM","NEG","OPEN"],
      "epistemic_boundary":"Chosen synthetic binary preferences, assumed noise/hazard/q regime; does not establish qualia, agency, real needs or GTRCM generativity",
      "device":str(jax.devices()),"jax":jax.__version__,"python":platform.python_version(),
      "parameters":{"subjects_per_seed":N,"seeds":SEEDS,"feedback_steps":T,"feedback_noise":NOISE,"memory_compression":"running sign and two recency traces, no private key archive"},
      "proof":{"no_feedback_pair":"For any response a to advice u, correctness in worlds y=u and y=-u sums exactly to 1. Mean <=1/2 for the two possible, observationally identical worlds.", "checked":True},
      "relationships":{},"group_specific":{}}
    scenarios=(("aligned",.15,.15,T),("discordant",.85,.85,T),
      ("ambiguous",.5,.5,T),("early_alignment_break",.15,.85,48),
      ("late_alignment_break",.15,.85,78),
      ("late_alignment_repair",.85,.15,78))
    for scenario,old,new,split in scenarios:
        out=[];strength=[]
        for seed in range(SEEDS):
            scores,a,b=simulate_relationship(jax.random.PRNGKey(10100+seed),float(old),float(new),split)
            out.append(np.asarray(scores));strength.append([float(a),float(b)])
        arr=np.stack(out)
        results["relationships"][scenario]={
           "q_old":old,"q_new":new,"change_step":split,
           "scores":{n:{"mean":float(arr[:,i].mean()),"seed_means":arr[:,i].tolist(),
                "seed_sd":float(arr[:,i].std(ddof=1))}for i,n in enumerate(POLICIES)},
           "mean_abs_running_evidence":np.mean(strength,axis=0).tolist()}
        print("REL",scenario,[(n,round(arr[:,i].mean(),4))for i,n in enumerate(POLICIES)],flush=True)
    # For group-specific needs, one universal mentor reliability is an unjustified simplification.
    for train_rare in (.02,.10,.25):
        means=[];cover=[];counts=[]
        for seed in range(SEEDS):
            metric,rate,c=simulate_group_specific(jax.random.PRNGKey(24000+seed),
                                                   float(train_rare),.15,.85,T)
            means.append(np.asarray(metric));cover.append(np.asarray(rate));counts.append(np.asarray(c))
        x=np.stack(means)  # seed x policy x [common, rare]
        rates=np.stack(cover)
        # Same learned model evaluated under two future importance distributions:
        futures={"routine":np.array([.90,.10]),"rare_need":np.array([.20,.80])}
        result={}
        for future,w in futures.items():
            report_scores=(x*w[None,None,:]).sum(axis=2)
            report_coverage=(rates*w[None,None,:]).sum(axis=2)
            result[future]={name:{"score_or_success_rate":float(report_scores[:,i].mean()),
                      "action_coverage":float(report_coverage[:,i].mean()),
                      "seed_scores":report_scores[:,i].tolist()}for i,name in enumerate(GROUP_POLICIES)}
        results["group_specific"][str(train_rare)]={"training_rare_rate":train_rare,
              "observed_counts_mean":np.mean(counts,axis=0).tolist(),
              "common_truth_flip_prob":.15,"rare_truth_flip_prob":.85,"futures":result}
        print("GROUP",train_rare,"counts",results["group_specific"][str(train_rare)]["observed_counts_mean"],
             "routine",[(n,round(result["routine"][n]["score_or_success_rate"],4))for n in GROUP_POLICIES],
             "rare",[(n,round(result["rare_need"][n]["score_or_success_rate"],4))for n in GROUP_POLICIES],flush=True)
    results["wall_seconds"]=time.perf_counter()-t
    p=Path(__file__).resolve().parent/"needs_mentoring_result.json"
    p.write_text(json.dumps(results,ensure_ascii=False,indent=2))
    print("SAVED",p,"SECONDS",results["wall_seconds"],flush=True)
if __name__=="__main__":report()
