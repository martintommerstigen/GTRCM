#!/usr/bin/env python3
"""Endogenous anomaly/novelty signal for memory correction (no change oracle).
Causal detector based only on current errors. No Rolf person or consciousness simulations.
"""
from pathlib import Path
import json,time
import numpy as np
import jax,jax.numpy as jnp
from jax import lax
from functools import partial
N=4096;K=32;T=180;SEEDS=6
Q=jnp.asarray([0.72/8]*8+[0.16/8]*8+[0.12/16]*16,jnp.float32)
Q_RARE=jnp.asarray([0.12/8]*8+[0.7/8]*8+[0.18/16]*16,jnp.float32)
names=["no_decay","fixed_080","last_only","global_shock_reset","global_shock_decay"]
ROOT=Path(__file__).resolve().parent
@partial(jax.jit,static_argnames=('case','noise'))
def simulate(key,case="stable",noise=0.18):
    ka,kb,kc=jax.random.split(key,3)
    labels=jnp.where(jax.random.bernoulli(ka,0.5,(N,K)),1.0,-1.0)
    events=jax.random.categorical(kb,jnp.log(Q),shape=(N,T))
    coin=jax.random.bernoulli(kc,noise,(N,T))
    if case=="mass_early": changed=(jnp.arange(K)<8);cut=100
    elif case=="mass_late":changed=(jnp.arange(K)<8);cut=155
    elif case=="one_common":changed=(jnp.arange(K)==0);cut=130
    elif case=="one_rare":changed=(jnp.arange(K)==9);cut=130
    else:changed=jnp.zeros((K,),jnp.bool_);cut=T+1
    truth=labels*jnp.where(changed[None,:],-1.,1.)
    initial_y=jnp.take_along_axis(labels,events,axis=1)
    flip=changed[events]&(jnp.arange(T)[None,:]>=cut)
    y=jnp.where(flip,-initial_y,initial_y)
    obs=jnp.where(coin,-y,y)
    def step(state,inp):
        votes,ema,alarms=state
        t,key,y=inp
        onehot=jax.nn.one_hot(key,K,dtype=jnp.bool_)
        old=jnp.take_along_axis(votes[3],key[:,None],axis=1)[:,0]
        # For updates after warmup, use prior sign to evaluate surprise.
        incorrect=jnp.where(jnp.abs(old)<1e-6,0.5,(old*y<0).astype(jnp.float32))
        new_ema=0.91*ema+0.09*incorrect
        alert=(new_ema>0.38)&(t>=50)
        alarms=alarms+alert.astype(jnp.int32)
        vc0=votes[0]+y[:,None]
        vc1=0.8*votes[1]+y[:,None]
        vc2=jnp.broadcast_to(y[:,None],(N,K))
        # During anomaly, revise individually contradicted traces.
        slow_update=0.985*votes[3]+y[:,None]
        contradictory=votes[3]*y[:,None]<0
        reset=jnp.where(alert[:,None]&contradictory,y[:,None],slow_update)
        variable_decay=jnp.where(alert[:,None],0.2,0.985)
        vvol=variable_decay*votes[4]+y[:,None]
        cand=jnp.stack([vc0,vc1,vc2,reset,vvol],axis=0)
        return (jnp.where(onehot[None,:,:],cand,votes),new_ema,alarms),None
    state=(jnp.zeros((len(names),N,K),jnp.float32),
           jnp.zeros((N,),jnp.float32),
           jnp.zeros((N,),jnp.int32))
    (scores,ema,alarms),_=lax.scan(step,state,(jnp.arange(T),events.T,obs.T))
    correct=(jnp.where(scores>=0,1.,-1.)==truth[None,:,:]).astype(jnp.float32)
    acc=jnp.mean(jnp.sum(correct*Q[None,None,:],axis=2),axis=1)
    rare_acc=jnp.mean(jnp.sum(correct*Q_RARE[None,None,:],axis=2),axis=1)
    false_alarm=jnp.mean(alarms)/T
    return acc,rare_acc,false_alarm
def main():
    start=time.perf_counter();print("DEVICE",jax.devices(),flush=True)
    results={}
    cases=["stable","mass_early","mass_late","one_common","one_rare"]
    for case in cases:
        a=[];b=[];alarms=[]
        for seed in range(SEEDS):
            x,y,z=simulate(jax.random.PRNGKey(1777+seed),case,0.18)
            a.append(np.asarray(x));b.append(np.asarray(y));alarms.append(float(z))
        x=np.stack(a);y=np.stack(b)
        results[case]={"routine":{name:{"accuracy":float(x[:,i].mean()),"seeds":x[:,i].tolist()}for i,name in enumerate(names)},
          "rare_future":{name:{"accuracy":float(y[:,i].mean()),"seeds":y[:,i].tolist()}for i,name in enumerate(names)},
          "alarm_fraction":float(np.mean(alarms))}
        print(case,"routine",[(name,round(results[case]["routine"][name]["accuracy"],4))for name in names],
              "alarm",round(np.mean(alarms),4),flush=True)
    out={"experiment":"surprise-triggered corrective plasticity","design":{"N":N,"K":K,"T":T,"seeds":SEEDS,
      "rules":names,"noisy_observation_rate":0.18,"alert_threshold":0.38,
      "ema":"0.91 previous +0.09 current prediction error",
      "when_alert":"either reset currently contradictory evidence or rapidly decay it",
      "no_future_oracle":True,"warning":"thresholds and model assumptions are exploratory, not selected for natural data"},
      "results":results,"duration_s":time.perf_counter()-start}
    p=ROOT/"endogenous_shock_result.json";p.write_text(json.dumps(out,ensure_ascii=False,indent=2))
    print("SAVED",p,"sec",round(out["duration_s"],2),flush=True)
if __name__=="__main__":main()
