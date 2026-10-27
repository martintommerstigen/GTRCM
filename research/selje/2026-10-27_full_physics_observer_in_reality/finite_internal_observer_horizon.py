#!/usr/bin/env python3
"""Selje 2026-10-27: exact finite-horizon bound for INTERNAL, COUPLED observers.

Discrete 1D reversible *representation*, not primitive spacetime:
  X_{k+1}(i)=X_{k-1}(i) XOR X_k(i-1) XOR X_k(i+1)
                         XOR (g_i AND M_k(i))
  M_{k+1}(i)=M_{k-1}(i) XOR (h_i AND X_k(i))
Observer/meter M and investigated variable X are jointly updated.
Given X_k, M_k, X_{k+1}, M_{k+1}, one recovers X_{k-1},M_{k-1} exactly.
The chosen spatial adjacency, history register, ticks, masks g/h and XOR
are explicit REP, not GTRCM GEN.

A remote initial-bit perturbation at graph distance d from a meter
cannot reach M at that meter before k=d+1 (assuming a single local
correlating step per tick), regardless of internal feedback.
For generic isolated perturbations, arrival exactly at d+1 by induction.
Thus identical records over a finite horizon cannot certify an
identical global continuation law or hidden state.

Multiple meters show distinct accessibility horizons.
"""
import json, time
from pathlib import Path
from functools import partial
import numpy as np
import jax
import jax.numpy as jnp
from jax import lax

SIZE=128
METERS=(0,32)
DISTS=jnp.asarray([1,2,3,4,6,8,12,16,20,24,28],jnp.int32)
BATCH=4096
REPLICATES=5
STEPS=35
HERE=Path(__file__).resolve().parent

def dynamics(initial_x, perturb_site, feedback):
    # initial_x: (batch,size), perturb_site scalar
    x=initial_x
    previous_x=jnp.zeros_like(x)
    m=jnp.zeros_like(x)
    previous_m=jnp.zeros_like(x)
    flipped = x.at[:, perturb_site].set(jnp.logical_not(x[:,perturb_site]))
    sensor=jnp.zeros((SIZE,),dtype=jnp.bool_).at[jnp.asarray(METERS)].set(True)
    feedback_mask=jnp.where(feedback,sensor,jnp.zeros_like(sensor))
    def step(state,_):
        xx,px,mm,pm=state
        nx=jnp.logical_xor(px,jnp.logical_xor(jnp.roll(xx,1,axis=-1),jnp.roll(xx,-1,axis=-1)))
        nx=jnp.logical_xor(nx,jnp.logical_and(mm,feedback_mask))
        nm=jnp.logical_xor(pm,jnp.logical_and(xx,sensor))
        # old current becomes previous
        return (nx,xx,nm,mm),jnp.stack([nm[:,0],nm[:,32]],axis=-1)
    state=(flipped,previous_x,m,previous_m)
    _,obs=lax.scan(step,state,None,length=STEPS)
    # obs shape STEPS,batch,2; obs[0] corresponds to k=1
    return obs

@jax.jit
def one_seed(key):
    init=jax.random.bernoulli(key,0.5,(BATCH,SIZE))
    baseline=dynamics(init,0,True) # unused flipped=0 baseline? Baseline needs unmodified x
    # For exact paired probes compare perturbations at two different locations:
    # generate no-flip baseline by flip at index=0 twice (as a literal private copy).
    # Differ only in chosen perturbation site relative to baseline.
    def clean_obs(x):
        previous_x=jnp.zeros_like(x)
        m=jnp.zeros_like(x)
        previous_m=jnp.zeros_like(x)
        sensor=jnp.zeros((SIZE,),dtype=jnp.bool_).at[jnp.asarray(METERS)].set(True)
        def step(state,_):
            xx,px,mm,pm=state
            nx=jnp.logical_xor(px,jnp.logical_xor(jnp.roll(xx,1,axis=-1),jnp.roll(xx,-1,axis=-1)))
            nx=jnp.logical_xor(nx,jnp.logical_and(mm,sensor))
            nm=jnp.logical_xor(pm,jnp.logical_and(xx,sensor))
            return (nx,xx,nm,mm),jnp.stack([nm[:,0],nm[:,32]],axis=-1)
        _,obs=lax.scan(step,(x,previous_x,m,previous_m),None,length=STEPS)
        return obs
    reference=clean_obs(init)
    disturbed=jax.vmap(lambda d:dynamics(init,d,True))(DISTS)
    # (n_dist, steps, batch, two meters)
    delta=disturbed!=reference[None,:,:,:]
    any_diff=jnp.any(delta,axis=2)
    # if a chosen perturbation reaches one sensor by t=d+1, all batches agree
    all_diff=jnp.all(delta,axis=2)
    return any_diff,all_diff

def inverse_check(key):
    # Direct algebra for reversible full register map.
    R=jax.random.bernoulli(key,0.5,(4,1,SIZE))
    x,px,m,pm=R[0],R[1],R[2],R[3]
    sensors=jnp.zeros((SIZE,),jnp.bool_).at[jnp.asarray(METERS)].set(True)
    xn=jnp.logical_xor(px,jnp.logical_xor(jnp.roll(x,1,-1),jnp.roll(x,-1,-1)))
    xn=jnp.logical_xor(xn,jnp.logical_and(m,sensors))
    mn=jnp.logical_xor(pm,jnp.logical_and(x,sensors))
    px_rec=jnp.logical_xor(xn,jnp.logical_xor(jnp.roll(x,1,-1),jnp.roll(x,-1,-1)))
    px_rec=jnp.logical_xor(px_rec,jnp.logical_and(m,sensors))
    pm_rec=jnp.logical_xor(mn,jnp.logical_and(x,sensors))
    return bool(jnp.all(px==px_rec) & jnp.all(pm==pm_rec))

def main():
    t=time.perf_counter()
    print("DEVICES",jax.devices(),"TRAJECTORIES",BATCH*REPLICATES*len(DISTS),flush=True)
    rows=[]
    for seed in range(REPLICATES):
        k=jax.random.PRNGKey(67000+seed)
        assert inverse_check(k)
        any_diff,all_diff=one_seed(k)
        observed=np.asarray(any_diff)
        all_observed=np.asarray(all_diff)
        for i,d in enumerate(np.asarray(DISTS)):
            for j,obs_site in enumerate(METERS):
                earliest=np.where(observed[i,:,j])[0]
                first=int(earliest[0]+1) if len(earliest)>0 else None
                graph_distance=min(abs(int(d)-obs_site),SIZE-abs(int(d)-obs_site))
                lower_bound=graph_distance+1
                assert first is None or first>=lower_bound, (d,obs_site,first,lower_bound)
                if lower_bound<=STEPS:
                    assert first==lower_bound, (d,obs_site,first,lower_bound)
                    assert bool(all_observed[i,first-1,j]),(d,first,seed)
                # no physically internal meter access before local signal
                assert not bool(observed[i,:min(lower_bound-1,STEPS),j].any())
                rows.append(dict(seed=seed,perturb_site=int(d),meter_site=obs_site,
                    graph_distance=graph_distance,guaranteed_indistinguishable_steps=graph_distance,
                    first_detection_step=first,all_batch_agree_at_first=bool(all_observed[i,first-1,j]) if first else None))
        print("SEED",seed,"PASS",len(DISTS),"remote probes",flush=True)
    out={"experiment":"finite_relational_accessibility_horizons_inside_reversible_coupled_ca",
       "status":["REP","DER","DEM","NEG","OPEN"],
       "date":"2026-10-27",
       "environment":{"jax":jax.__version__,"devices":str(jax.devices())},
       "assumptions":{"lattice_size":SIZE,"two_internal_meters":list(METERS),"distance_sites":[int(x)for x in np.asarray(DISTS)],
          "batch_per_seed":BATCH,"replicate_seeds":REPLICATES,"steps":STEPS,"seed_initial":67000,
          "tick_not_fundamental_time":True,"nodes_not_ontic_primitive":True,
          "measuring_agents_represented_as_coupled_registers_not_phenomenal_subjects":True},
       "exact_bound":"for perturbation initial_x at graph distance d from meter i, meter record history through step d is identical, with first possible difference at d+1",
       "reversibility":"recover x_previous and m_previous from new and current plus coupling masks by XOR",
       "negative":"same finite internal measured history does not identify complete current remote difference or future observations",
       "positive":"internal measurement differences are created by local coupled dynamics; two meters at different locations have different first-accessible horizons",
       "limits":"Chosen graph, finite propagation, XOR dynamics, 1D, synchronous ticks, sensor coupling and meters all imported. This is not GR/QM/SM or a derivation of time, space, consciousness or a global omega.",
       "records":rows,"runtime_seconds":time.perf_counter()-t}
    path=HERE/"finite_internal_observer_horizon_results.json"
    path.write_text(json.dumps(out,ensure_ascii=False,indent=2))
    print("PASSED",len(rows),"meter-path tests","SECONDS",round(out["runtime_seconds"],3),"FILE",path,flush=True)

if __name__=="__main__":main()
