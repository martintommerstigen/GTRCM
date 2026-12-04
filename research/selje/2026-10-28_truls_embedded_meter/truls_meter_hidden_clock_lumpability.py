#!/usr/bin/env python3
"""Exact CTMC lumpability gate after dropping a physically active meter bit.

Truls q2 B active chosen hazard classes: C at 4a, failure F at b.
Physical meter M:0->1 fires at mu; then F hazard becomes rho*b.
If projecting (B,M0),(B,M1) to same B, strong lumpability requires
equal total rates to F: b=rho*b => rho=1 for b>0. No generic free
time-homogeneous Markov B when observer's memory changes kinetics.
The visible B hold-time distribution is a phase-type sum of exponentials.
"""
import math,json
from pathlib import Path
import numpy as np
import jax
import jax.numpy as jnp

N=1048576;SEEDS=5
TIMES=(.10,.30,.50,1.)
@jax.jit
def sample(key,a,b,mu,rho):
    k0,k1,k2=jax.random.split(key,3)
    r0=4*a+b
    r1=4*a+rho*b
    T0=-jnp.log(jax.random.uniform(k0,(N,),minval=1.e-7,maxval=1.))/(r0+mu)
    sensor=jax.random.uniform(k1,(N,)) < mu/(r0+mu)
    T1=-jnp.log(jax.random.uniform(k2,(N,),minval=1.e-7,maxval=1.))/r1
    hold=T0+jnp.where(sensor,T1,0.)
    return jnp.array([jnp.mean((hold>t).astype(jnp.float32)) for t in TIMES])
def formula(t,a,b,mu,rho):
    r0=4*a+b;r1=4*a+rho*b
    if mu==0:return math.exp(-r0*t)
    d=(r0+mu)-r1
    if abs(d)<1.e-12:return math.exp(-r1*t)*(1+mu*t)
    return math.exp(-(r0+mu)*t)+mu*(math.exp(-r1*t)-math.exp(-(r0+mu)*t))/d
def main():
    print("DEVICE",jax.devices(),flush=True)
    results=[]
    for rho in (.5,1.,2.):
      for mu in (0.,1.,3.):
        truths=np.asarray([formula(t,1.,1.,mu,rho) for t in TIMES])
        rows=[]
        for seed in range(SEEDS):
            got=np.asarray(sample(jax.random.PRNGKey(400+seed),1.,1.,mu,rho))
            rows.append(got)
        arr=np.stack(rows)
        for j,t in enumerate(TIMES):
            p=truths[j];error=math.sqrt(p*(1-p)/(N*SEEDS))
            assert abs(arr[:,j].mean()-p)<6*max(error,1./(N*SEEDS)),(rho,mu,t,p,arr[:,j].mean())
        if rho==1 or mu==0:assert all(abs(formula(t,1,1,mu,rho)-math.exp(-5*t))<1e-10 for t in TIMES)
        results.append(dict(rho=rho,mu=mu,time=list(TIMES),
            exact_survival=truths.tolist(),gpu_seed_survival=arr.tolist(),
            visible_B_kinetics_strong_lumpability=(rho==1. or mu==0.)))
        print("PASS rho",rho,"mu",mu,"S_B(.5)",round(truths[2],8),
              "Markov_if_no_hidden_rate_effect",rho==1 or mu==0,flush=True)
    assert abs(formula(.5,1,1,3,2)-(1.5*math.exp(-3)-.5*math.exp(-4)))<1e-12
    out={"status":["REP","DER","DEM","NEG","OPEN"],
      "model":"B0 --mu--> B1; each B to C at 4a; each B to F at b or rho*b respectively",
      "strong_lumpability_condition":"rho=1 (for b>0, B0/B1 observational projection); if mu=0 the B1 state is unreachable from prepped B0 but not globally lumpable for rho!=1",
      "exit_survival":"S(t)=exp(-(r0+mu)*t)+mu*(exp(-r1*t)-exp(-(r0+mu)*t))/(r0+mu-r1); r0=4a+b,r1=4a+rho*b",
      "degenerate_case":"if r0+mu=r1, S(t)=exp(-r1*t)(1+mu*t)",
      "N_per_seed":N,"SEEDS":SEEDS,"device":str(jax.devices()),"results":results,
      "boundary":"Exact selected CTMC. The internal meter is physically modeled; clocks and rates are not GTRCM-generated; sampling output only is an analyst test."}
    target=Path(__file__).with_name("truls_meter_hidden_clock_lumpability_results.json")
    target.write_text(json.dumps(out,indent=2))
    print("PASS",len(results),"conditions and",len(results)*SEEDS,"JAX ensembles. SAVED",target)
if __name__=="__main__":main()
