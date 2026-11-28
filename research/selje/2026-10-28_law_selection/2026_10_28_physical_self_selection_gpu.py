#!/usr/bin/env python3
"""Independent JAX GPU check of physically coupled event-comparator 'birth gate'.

U is physically assumed shared noise register to two K4 source/clock races;
V independent local source/clock race register. Gate output:
  birth=(p_blank<=U<p_hidden) AND (V<p_blank).
No analytical private-need oracle in gate. No stochastic potential chosen
without a physical bath: uniform bath is still imported REP.
"""
from pathlib import Path
import jax,jax.numpy as jnp
import json,math,numpy as np
N=1<<18
SEEDS=6
@jax.jit
def sample(key,pb,ph):
    ku,kv=jax.random.split(key)
    U=jax.random.uniform(ku,(N,))
    V=jax.random.uniform(kv,(N,))
    contrast=jnp.logical_and(U>=pb,U<ph)
    mobile=V<pb
    gate=jnp.logical_and(contrast,mobile)
    return jnp.array([jnp.mean(contrast.astype(jnp.float32)),
       jnp.mean(mobile.astype(jnp.float32)),
       jnp.mean(gate.astype(jnp.float32))])
def run():
    print("DEVICE",jax.devices(),flush=True)
    out=[]
    for eta in (0.,.1,.45,.9,1.,1.5,2.5):
        pb=4/(9+10*eta)
        ph=4/9
        expected=np.asarray([ph-pb,pb,pb*(ph-pb)])
        arr=[]
        for seed in range(SEEDS):
            x=sample(jax.random.PRNGKey(280000+seed),float(pb),float(ph))
            arr.append(np.asarray(x))
        arr=np.stack(arr);avg=arr.mean(axis=0)
        for j in range(3):
            err=math.sqrt(expected[j]*(1-expected[j])/(N*SEEDS))
            assert abs(avg[j]-expected[j])<6*max(err,1e-6),(eta,j,avg[j],expected[j])
        out.append(dict(eta=eta,exact_expected=expected.tolist(),gpu_mean=avg.tolist(),
                        six_seed_event_fractions=arr.tolist()))
        print("PASS eta",eta,"born",round(avg[2],8),"exact",round(expected[2],8),flush=True)
    target=Path(__file__).with_name("2026_10_28_physical_self_selection_gpu_results.json")
    target.write_text(json.dumps({"status":["REP","DER","DEM","NEG","OPEN"],
     "trial_count":N*SEEDS*len(out),"events":out,
     "source":"Physical event gate from explicitly correlated two source/clock experiments and independent third",
     "limitations":"Bath, underlying event rates, trait inheritance and gate assumed; not an ontic law or actual evolution."},indent=2))
    print("PASS",N*SEEDS*len(out),"joint GPU source/clock gate events; SAVED",target,flush=True)
if __name__=="__main__":run()
