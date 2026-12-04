#!/usr/bin/env python3
"""Finite-horizon nonidentifiability of an ACTUAL local update rule, not only remote state.

Both world-models are reversible two-level lattice dynamics with local observer
registers M at i=0,32. They differ in a single remote local update coefficient
s_d: X_next[d] has an extra XOR X_current[d] in modified world.
The source X_current[d]=True at initial stage, so the first divergence is
at X_1[d]. It cannot affect internal meter at location o until step
k = 1 + distance(d,o) + 1 = distance(d,o)+2.
No independent external observation is fed back; simulation program is a
fallible verification instrument, not a privileged physical oracle.
"""
from pathlib import Path
import json,time
import numpy as np
import jax
import jax.numpy as jnp
from jax import lax

SIZE=128
METERS=(0,32)
SITES=(3,7,15,23,28)
BATCH=4096
SEEDS=5
STEPS=36
@jax.jit
def simulate(key,remote_site,defect):
    init=jax.random.bernoulli(key,0.5,(BATCH,SIZE))
    init=init.at[:,remote_site].set(True)
    x=init; px=jnp.zeros_like(x)
    m=jnp.zeros_like(x); pm=jnp.zeros_like(x)
    sensor=jnp.zeros((SIZE,),dtype=jnp.bool_).at[jnp.asarray(METERS)].set(True)
    defect_mask=jnp.zeros((SIZE,),dtype=jnp.bool_).at[remote_site].set(defect)
    def step(state,_):
        xx,prev_x,mm,prev_m=state
        new_x=jnp.logical_xor(prev_x,jnp.logical_xor(jnp.roll(xx,1,-1),jnp.roll(xx,-1,-1)))
        new_x=jnp.logical_xor(new_x,jnp.logical_and(mm,sensor))
        new_x=jnp.logical_xor(new_x,jnp.logical_and(xx,defect_mask))
        new_m=jnp.logical_xor(prev_m,jnp.logical_and(xx,sensor))
        return (new_x,xx,new_m,mm),jnp.stack([new_m[:,0],new_m[:,32]],axis=-1)
    _,rec=lax.scan(step,(x,px,m,pm),None,length=STEPS)
    return rec

def main():
    t=time.perf_counter();rows=[]
    print("DEVICES",jax.devices(),flush=True)
    for seed in range(SEEDS):
      for site in SITES:
        key=jax.random.PRNGKey(34000+seed)
        a=np.asarray(simulate(key,site,False))
        b=np.asarray(simulate(key,site,True))
        neq=(a!=b)
        for sensor in METERS:
            idx=METERS.index(sensor)
            delta=neq[:,:,idx].any(axis=1)
            earliest=np.where(delta)[0]
            first=int(earliest[0]+1) if len(earliest) else None
            d=min(abs(site-sensor),SIZE-abs(site-sensor))
            expected=d+2
            assert first==expected,(site,sensor,first,expected)
            assert bool(neq[expected-1,:,idx].all()),(site,sensor,seed)
            assert not bool(neq[:expected-1,:,idx].any())
            rows.append(dict(seed=seed,defect_site=site,meter_site=sensor,graph_distance=d,
              first_detection_step=first,matched_internal_records_through_step=expected-1,
              number_initial_worlds=BATCH))
      print("SEED",seed,"PASS",flush=True)
    p=Path(__file__).resolve().parent/"finite_rule_identifiability_results.json"
    result={"experiment":"strict_finite_horizon_law_underdetermination_for_internal_probes",
      "statuses":["REP","DER","DEM","NEG","OPEN"],
      "assumptions":{"size":SIZE,"meters":METERS,"defect_sites":SITES,"steps":STEPS,
         "batch":BATCH,"seeds":SEEDS,"rule":"x'=xprev xor neighborL xor neighborR xor meter_feedback xor (s_i & x_current); m'=mprev xor sensed_x",
         "defect_localized_at_site":True,"defect_initial_source_one":True,
         "reversible_by_recovery_of_previous_step":True},
      "derivation":"change in onsite rule first changes remote x at step 1; a radius-1 influence propagates to meter site no faster than distance d; register sees x from prior step; lower bound d+2, saturated by single shortest path",
      "records":rows,"runtime_s":time.perf_counter()-t,
      "limitations":"Rule alternative is remote inhomogeneity and presupposes lattice, XOR, clocks, meter definition. Distinguishes finite internal observational accessibility, NOT metaphysical observer-independent global state or all laws."}
    p.write_text(json.dumps(result,indent=2))
    print("PASS",len(rows),"law-pairs","seconds",round(result["runtime_s"],4),"RESULT",p,flush=True)
if __name__=="__main__":main()
