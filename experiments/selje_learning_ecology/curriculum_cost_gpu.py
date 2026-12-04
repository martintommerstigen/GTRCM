#!/usr/bin/env python3
"""Finite teaching resource: choose what experiences to make available.
Synthetic mentoring scaffold, not a biological or moral law.
"""
from pathlib import Path
import json,time
import numpy as np
import jax, jax.numpy as jnp
N=32768;SEEDS=10;B=24;COST_COMMON=1;COST_RARE=3
RARE_OPTIONS=list(range(9))
TRAIN_ALLOC=[(B-3*n,n) for n in RARE_OPTIONS]
SCENARIOS=[("opposed_rare_needs",.15,.85),("uninformative_rare_needs",.15,.5),("both_need_independent_adaptation",.75,.85),("close_to_uncertain_both",.57,.58)]
NOISE_LEVELS=(.05,.20,.35)
FUTURES={"mostly_common":(.9,.1),"mostly_rare":(.2,.8),"balanced":(.5,.5)}
@jax.jit
def one_seed(key,q_common,q_rare,noise):
    k1,k2,k3,k4=jax.random.split(key,4)
    m_common=jnp.where(jax.random.uniform(k1,(N,B))>=q_common,1.,-1.)
    m_rare=jnp.where(jax.random.uniform(k2,(N,B//COST_RARE))>=q_rare,1.,-1.)
    r1=jnp.where(jax.random.uniform(k3,(N,B))>=noise,1.,-1.)
    r2=jnp.where(jax.random.uniform(k4,(N,B//COST_RARE))>=noise,1.,-1.)
    common=jnp.cumsum(m_common*r1,axis=1)
    rare=jnp.cumsum(m_rare*r2,axis=1)
    acc=[]
    for nc,nr in TRAIN_ALLOC:
        sc=jnp.where(nc>0,common[:,max(nc-1,0)],0.)
        sr=jnp.where(nr>0,rare[:,max(nr-1,0)],0.)
        pc=jnp.where(sc>=0,1.-q_common,q_common)
        pr=jnp.where(sr>=0,1.-q_rare,q_rare)
        acc.append(jnp.stack([jnp.mean(pc),jnp.mean(pr)]))
    return jnp.stack(acc)
def main():
    start=time.perf_counter()
    print("DEVICE",jax.devices(),"N",N,"SEEDS",SEEDS,flush=True)
    result={"experiment":"finite-cost upbringing as access to feedback",
     "limits":"Private needs preselected binary labels; teacher can offer safe feedback at stipulated costs; no spontaneous curriculum, consciousness, or CORE updates",
     "assumptions":{"N":N,"seeds":SEEDS,"resource_budget":B,"common_cost":COST_COMMON,"rare_cost":COST_RARE,
        "allocations_common_rare":TRAIN_ALLOC,"future_query_mix_unknown_to_candidate_policies":True,"warning":"best allocation printed for each future is a RETROSPECTIVE ORACLE diagnostic, not a learned curriculum; tie -> follow teacher"},
     "scenarios":{}}
    for name,qc,qr in SCENARIOS:
        for noise in NOISE_LEVELS:
            trials=[]
            for seed in range(SEEDS):
                trial=np.asarray(one_seed(jax.random.PRNGKey(seed+102763),qc,qr,noise))
                trials.append(trial)
            arr=np.stack(trials) # seeds x allocations x category
            rec={"q_common":qc,"q_rare":qr,"feedback_noise":noise,"allocations":{}}
            for i,(nc,nr) in enumerate(TRAIN_ALLOC):
                rates=arr[:,i,:]
                rec["allocations"][str(nr)]={"common_probes":nc,"rare_probes":nr,
                    "category_mean":rates.mean(axis=0).tolist(),
                    "future":{f:{"mean":float(np.mean(rates@np.array(w))),
                                   "seed_scores":(rates@np.array(w)).tolist()}for f,w in FUTURES.items()}}
            for future in FUTURES:
                seq=[rec["allocations"][str(k)]["future"][future]["mean"]for k in RARE_OPTIONS]
                best=RARE_OPTIONS[int(np.argmax(seq))]
                print("SCENARIO",name,"noise",noise,"future",future,
                      "best_nrare",best,"score",round(max(seq),4),
                      "no_rare",round(seq[0],4),"all_rare",round(seq[-1],4),flush=True)
            result["scenarios"][f"{name}/noise={noise}"]=rec
    result["runtime_seconds"]=time.perf_counter()-start
    path=Path(__file__).resolve().parent/"curriculum_cost_result.json"
    path.write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print("SAVED",path,"seconds",round(result["runtime_seconds"],2),flush=True)
if __name__=="__main__":main()
