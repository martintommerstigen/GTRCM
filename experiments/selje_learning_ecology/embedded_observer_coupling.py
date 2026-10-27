#!/usr/bin/env python3
"""Selje: observer-in-system counterexample audit (2026-10-27).

REP: coupled linear registers x (investigated process) and m (record-forming
process) are *both inside the represented state*. Their partition is for
calculation, not an ontological world/outside division. Algorithmic steps
are not a fundamental time postulate.

M_c,g: [x',m'] = [a*x + c*m, g*x + b*m], m0=0.
For x0 != 0:
  x1=a*x0; m1=g*x0; m2=g*(a+b)*x0;
  x2=(a*a+c*g)*x0;
  m3=g*(a*a+a*b+b*b+c*g)*x0.
Thus m1 and m2 are IDENTICAL for c=0 and c>0; m3 differs by c*g*g*x0.
This is a finite observational non-identifiability result, not a
consciousness result, not an ontology proof, not a no-go for physics.
"""
from pathlib import Path
import json
import time
import numpy as np
import jax
import jax.numpy as jnp
from jax import lax

N=131072
SEEDS=6
A=0.6
B=0.3
G=0.45
C=0.5
HERE=Path(__file__).resolve().parent

@jax.jit
def trajectory(x0, c, g):
    m0=jnp.zeros_like(x0)
    def forward(state,_):
        x,m=state
        xn=A*x+c*m
        mn=g*x+B*m
        return (xn,mn), jnp.stack([xn,mn],axis=-1)
    (_, _),history=lax.scan(forward,(x0,m0),None,length=4)
    return jnp.concatenate([jnp.stack([x0,m0],axis=-1)[None,:,:],history],axis=0)

def main():
    t0=time.perf_counter()
    print("DEVICE",jax.devices(), flush=True)
    rows=[]
    for seed in range(SEEDS):
        x0=jax.random.normal(jax.random.PRNGKey(5100+seed),(N,),dtype=jnp.float32)
        unobserved=trajectory(x0,0.,0.)
        one_way=trajectory(x0,0.,G)
        two_way=trajectory(x0,C,G)
        opposite=trajectory(x0,C,-G)
        xu,mu=unobserved[:,:,0],unobserved[:,:,1]
        xo,mo=one_way[:,:,0],one_way[:,:,1]
        xt,mt=two_way[:,:,0],two_way[:,:,1]
        xn,mn=opposite[:,:,0],opposite[:,:,1]
        # The record m1,m2 cannot identify feedback c. m3 can.
        max_m12=float(jnp.max(jnp.abs(mo[1:3]-mt[1:3])))
        max_x1=float(jnp.max(jnp.abs(xo[1]-xt[1])))
        assert max_m12<1e-6 and max_x1<1e-6
        norm=float(jnp.sqrt(jnp.mean(x0*x0)))
        err_x2=float(jnp.sqrt(jnp.mean((xt[2]-xo[2])**2)))
        err_m3=float(jnp.sqrt(jnp.mean((mt[3]-mo[3])**2)))
        err_x3=float(jnp.sqrt(jnp.mean((xt[3]-xo[3])**2)))
        err_opp=float(jnp.sqrt(jnp.mean((xn[2]-xo[2])**2)))
        model_x2=A*A*x0
        total_excess=float(jnp.sqrt(jnp.mean((xt[2]-model_x2)**2)))
        assert abs(err_x2 - abs(C*G)*norm)<1e-5
        assert abs(err_m3 - abs(C*G*G)*norm)<1e-5
        assert abs(total_excess-abs(C*G)*norm)<1e-5
        assert float(jnp.max(jnp.abs(xo-xu))) < 1e-6  # measurement record not necessarily backaction on target
        assert float(jnp.max(jnp.abs(mt[1]))) > .01  # record-forming difference inside model
        rows.append(dict(seed=seed,
              rms_x0=norm,
              max_abs_m12_two_way_minus_one_way=max_m12,
              normalized_second_step_backaction=err_x2/norm,
              normalized_third_record_difference=err_m3/norm,
              normalized_opposite_sensor_backaction=err_opp/norm,
              normalized_third_step_target_difference=err_x3/norm))
    out={
      "experiment":"endogenous_observer_closed_coupling_audit",
      "date":"2026-10-27",
      "status":["REP","DER","DEM","NEG","OPEN"],
      "assumptions":{
         "algorithmic_steps_not_primitive_time":True,"n_per_seed":N,"seeds":SEEDS,
         "a":A,"b":B,"g":G,"c":C,"m0":0.,
         "toy_linear_registers_not_emergent_individuation":True,
         "oracle_warning":"x trajectories accessible to the experiment designer for falsification; this is NOT a physical outside observer"},
      "formulae":{
        "map":"x_next=a*x+c*m; m_next=g*x+b*m",
        "record1":"m1=g*x0",
        "record2":"m2=g*(a+b)*x0",
        "target2":"x2=(a*a+c*g)*x0",
        "record3":"m3=g*(a*a+a*b+b*b+c*g)*x0",
        "causal_observational_gap":"same m1,m2 and x1 for one_way vs two_way, but x2 and m3 differ"},
      "per_seed":rows,
      "mean_normalized_second_step_backaction":float(np.mean([r["normalized_second_step_backaction"] for r in rows])),
      "mean_normalized_third_record_difference":float(np.mean([r["normalized_third_record_difference"] for r in rows])),
      "limits":["One-way measurement can change the record while leaving target unchanged.",
        "An isolated target dynamics equation omits paths via the record in a feedback regime.",
        "Embodiment of observer does not prove nonzero backaction on every measured target.",
        "The model presupposes two registers, coupling constants and a simulation clock. None are GEN from GTRCM.",
        "No result about phenomenal consciousness or the existence of a true whole-state oracle."],
      "device":str(jax.devices()),"runtime_s":time.perf_counter()-t0
    }
    p=HERE/"embedded_observer_result.json"
    p.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding="utf-8")
    print("PASS",
      "RMS target back-action normalized",round(out["mean_normalized_second_step_backaction"],7),
      "RMS delayed record difference normalized",round(out["mean_normalized_third_record_difference"],7),
      "seeds",SEEDS, "subjects/seed",N,flush=True)
    print("SAVED",p,flush=True)
if __name__=="__main__":main()
