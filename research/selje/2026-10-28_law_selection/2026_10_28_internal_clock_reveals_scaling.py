#!/usr/bin/env python3
"""Selje: finite internal clock exposes rate scale hidden by source-port-only choice.

Physical source at K4 root, current archive has either blank or invisible
nonroot triangle holonomy. Only root-adjacent bonds report, so both have
same direct sensor readings. Truls eta-law modulates rates.
Without a physical reference clock, conditional *which exit port* is
uniform 1/3 under BOTH configurations, for any eta>=0.
With an internal (locally enabled) clock of hazard gamma>0, the actual
first event is among three source exits and one clock tick. It has TV
difference >0 when eta>0. Scaling both source and clock hazards by any
common positive k leaves the whole recorded race distribution unchanged.

Thus the model generates only *relational* rate comparisons (r/gamma),
not a preferred absolute micro-time. The event-type result needs an
actual physical latch and its resources; our sampler is a test, not that
latch. All graph/hazard/clock mechanics are assumed REP.
"""
from fractions import Fraction as F
from pathlib import Path
import json,math
import jax
import jax.numpy as jnp
import numpy as np
D=1<<18;SEEDS=5
def hazards(eta,hidden,gamma=F(3),k=F(1)):
    alpha=F(4,5)/(1+2*eta)
    a=[alpha*(1+2*eta if hidden else 1)]*3
    return [k*v for v in a]+[k*gamma]
def dist(weights):
    return [r/sum(weights) for r in weights]
def tv(p,q):return sum(abs(a-b) for a,b in zip(p,q))/2
@jax.jit
def sample_one(key,weights):
    u=jax.random.uniform(key,(D,),dtype=jnp.float32)
    cuts=jnp.cumsum(weights/jnp.sum(weights))
    outcomes=(u[:,None]>cuts[None,:]).sum(axis=1)
    return jnp.bincount(outcomes,length=4)/D
def main():
    results=[]
    for eta in (F(0),F(1,100),F(1,10),F(1,2),F(1),F(2),F(5)):
        a=hazards(eta,False);b=hazards(eta,True)
        pa,pb=dist(a),dist(b)
        assert all(v==F(1,3) for v in dist(a[:3]))
        assert all(v==F(1,3) for v in dist(b[:3]))
        f=F(40)*eta/(9*(9+10*eta))
        assert tv(pa,pb)==f
        assert pa[3]==1-F(4)/(9+10*eta)
        assert pb[3]==F(5,9)
        for common in (F(1,7),F(1),F(7),F(1000)):
            assert dist(hazards(eta,False,k=common))==pa
            assert dist(hazards(eta,True,k=common))==pb
        sample={}
        if eta in (F(0),F(1,10),F(1),F(2)):
            for label,w,expected in (("blank",a,pa),("hidden",b,pb)):
                outcomes=np.stack([np.asarray(sample_one(jax.random.PRNGKey(527+int(eta*100)*30+seed),jnp.asarray([float(v) for v in w]))) for seed in range(SEEDS)])
                mean=outcomes.mean(axis=0)
                tol=np.asarray([6*math.sqrt(float(p)*(1-float(p))/(D*SEEDS))+.00001 for p in expected])
                assert np.all(abs(mean-np.asarray([float(v) for v in expected]))<tol),(eta,label,mean,expected,tol)
                sample[label]={"mean":mean.tolist(),"per_seed":outcomes.tolist()}
        results.append({"eta":str(eta),"source_hazards_blank":[str(x) for x in a[:3]],
            "source_hazards_hidden":[str(x) for x in b[:3]],
            "blank_four_outcome_distribution":[str(x) for x in pa],
            "hidden_four_outcome_distribution":[str(x) for x in pb],
            "without_clock_source_port_only":"(1/3,1/3,1/3) for BOTH",
            "with_physical_clock_TV":str(f),
            "common_rate_rescaling_k_invariance":True,
            "gpu":sample})
        print("PASS eta",str(eta),"TV",str(f),"source-only:no-information, clock adds",flush=True)
    r={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
      "theorem":"For physical source-edge hazards (r_i) and local clock gamma, event probabilities r_i/(R+gamma) and gamma/(R+gamma). Without clock, port choice r_i/R ignores positive global scaling. Adding a physical clock with fixed relative gamma can identify scaling; simultaneous scaling all rates leaves the race invariant.",
      "Truls_cross_test":"blank vs inaccessible triangle in rooted K4, Truls eta-feedback law",
      "source_only_undetectable":True,
      "clock_relation_exact":"TV=40 eta/[9(9+10eta)] for eta>=0",
      "clock_gamma":3,"gpu_device":str(jax.devices()),"trials_per_seed":D,"seeds":SEEDS,
      "exact_conditions":results,
      "limits":["The clock is a physically specified event channel but its preparation/repetition and the winner register cost are external assumptions.",
       "No ontically fundamental clock or Poisson time exists in this demonstration.",
       "The statistic is a property of assumed Truls dynamics; it does not select eta or constants.",
       "The GPU simulation uses an external audit of which event wins. Physical-latch implementation remains a needed extra process."]}
    p=Path(__file__).with_name("2026_10_28_internal_clock_reveals_scaling_results.json")
    p.write_text(json.dumps(r,indent=2,ensure_ascii=False))
    print("PASS",len(results),"exact etas, 8 MC cases x 5 JAX seeds, saved",p)
if __name__=="__main__":main()
