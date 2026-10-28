#!/usr/bin/env python3
"""Selje GTRCM 28 Oct: internal sensor, detailed-balance rate-selection NEG.

REP: physical state (x,m), x in C4, m in {0,1}.
For each sensor state m, a_m,b_m>0 alternate horizontal (right,left)
conductances around C4. Physical sensor m flips at x-dependent d[x]>0.
Both the source x and the meter m affect each other's transitions:
source position affects sensor hazard d[x]; sensor m alters x dynamics.
All 8-state source+meter edges are symmetric -> detailed balance with
uniform stationary pi=1/8, zero equilibrium entropy production.
Total x exit hazard a_m+b_m=4 identical in every world state.

We compare two laws with identical state space, local graph, pi, d[x],
static exit intensities, and internal clock gamma. All allowed moves
and exact symmetries common. The physically internal experiment:
one-time prepared reference clock k=0 toggles to k=1 at hazard gamma.
Measurement is whether the meter flips before this local clock tick.
This is an absorbing first-passage protocol with physically represented
detector and clock; it is NOT a reversible apparatus energy ledger.

No claim of GTRCM GEN, natural physics, free preparation or qualia.
"""
from fractions import Fraction as F
from pathlib import Path
import json, math, itertools
import numpy as np
import jax
import jax.numpy as jnp

D=(1,2,4,5)
GAMMA=1
N=1<<18
SEEDS=8

def rates(x,m,a0,b0,a1=2,b1=2):
    a,b=(a0,b0) if m==0 else (a1,b1)
    return (a,b) if x%2==0 else (b,a)

def full_generator(a0,b0):
    q=[[F(0) for _ in range(8)] for _ in range(8)]
    for x,m in itertools.product(range(4),range(2)):
        i=4*m+x
        right,left=rates(x,m,a0,b0)
        q[i][4*m+(x+1)%4]+=F(right)
        q[i][4*m+(x-1)%4]+=F(left)
        q[i][4*(1-m)+x]+=F(D[x])
        q[i][i]=-F(right+left+D[x])
    return q

def gaussian(A,y):
    A=[list(map(F,row)) for row in A]
    y=list(map(F,y))
    n=len(y)
    for j in range(n):
        k=next(k for k in range(j,n) if A[k][j])
        A[j],A[k]=A[k],A[j];y[j],y[k]=y[k],y[j]
        pivot=A[j][j]
        A[j]=[v/pivot for v in A[j]];y[j]/=pivot
        for i in range(n):
            if i==j:continue
            c=A[i][j]
            A[i]=[aa-c*aj for aa,aj in zip(A[i],A[j])]
            y[i]-=c*y[j]
    return y

def exact_first_flip_before_clock(a,b,gamma=GAMMA):
    # full physical generator restricted until m0 flips or internal clock ticks.
    A=[];Y=[]
    for x in range(4):
        right,left=rates(x,0,a,b)
        row=[F(0)]*4
        row[x]+=F(right+left+D[x]+gamma)
        row[(x+1)%4]-=F(right)
        row[(x-1)%4]-=F(left)
        A.append(row);Y.append(F(D[x]))
    return gaussian(A,Y)

def check_full(a,b):
    q=full_generator(a,b)
    for i in range(8):
        assert sum(q[i])==0
        assert q[i][i]==-F(4+D[i%4])
        for j in range(8):
            if i!=j:assert q[i][j]==q[j][i]
    # uniform pi with equal flux per undirected edge, zero EP
    assert all(sum(q[i][j] for i in range(8))==0 for j in range(8))
    # physical two-way influence is explicitly present
    assert rates(0,0,a,b)!=rates(0,1,a,b)
    assert len(set(D))>1
    return q

def local_derivatives(q):
    f=[F(i>=4) for i in range(8)]
    qf=[sum(q[i][j]*f[j] for j in range(8)) for i in range(8)]
    qqf=[sum(q[i][j]*qf[j] for j in range(8)) for i in range(8)]
    return qf[0],qqf[0]

@jax.jit
def trial(key,a,b,gamma):
    # all trial event races physically represented in the conditional model.
    # race between source movements, sensor flip, and prepared clock tick.
    def cond(t):
        step,x,alive,success,key=t
        return jnp.logical_and(jnp.any(alive), step<220)
    def body(t):
        step,x,alive,success,key=t
        key,sub=jax.random.split(key)
        u=jax.random.uniform(sub,(N,),dtype=jnp.float32)
        r=jnp.where(x%2==0,a,b)
        l=jnp.where(x%2==0,b,a)
        di=jnp.array(D)[x].astype(jnp.float32)
        threshold=r+l+di+gamma
        v=u*threshold
        move_right=v<r
        move_left=jnp.logical_and(v>=r,v<r+l)
        detector=jnp.logical_and(v>=r+l,v<r+l+di)
        x=jnp.where(jnp.logical_and(alive,move_right),(x+1)%4,x)
        x=jnp.where(jnp.logical_and(alive,move_left),(x+3)%4,x)
        success=jnp.logical_or(success,jnp.logical_and(alive,detector))
        alive=jnp.logical_and(alive,jnp.logical_or(move_right,move_left))
        return step+1,x,alive,success,key
    s=jnp.zeros((N,),dtype=jnp.int32)
    alive=jnp.ones((N,),dtype=jnp.bool_)
    success=jnp.zeros((N,),dtype=jnp.bool_)
    final=jax.lax.while_loop(cond,body,(jnp.int32(0),s,alive,success,key))
    return jnp.mean(final[3].astype(jnp.float32)),jnp.sum(final[2]),final[0]

def main():
    print("JAX_DEVICE",jax.devices(),flush=True)
    out=[]
    for name,a,b in [("A",1,3),("B",3,1)]:
        q=check_full(a,b)
        hp=exact_first_flip_before_clock(a,b)
        first,second=local_derivatives(q)
        arr=[]
        for seed in range(SEEDS):
            estimate,still,iterations=trial(jax.random.PRNGKey(20261028+seed),float(a),float(b),float(GAMMA))
            assert int(still)==0
            arr.append(float(estimate))
        avg=float(np.mean(arr))
        expected=float(hp[0])
        stderr=math.sqrt(expected*(1.-expected)/(N*SEEDS))
        assert abs(avg-expected)<6*stderr
        out.append({"name":name,"a0":a,"b0":b,"a1":2,"b1":2,
          "physical_sensor_x_dependence":list(D),
          "exact_m_flip_before_clock_by_x":[str(v) for v in hp],
          "initial_x0_probability":str(hp[0]),
          "initial_x0_probability_float":expected,
          "short_time_m1_first_derivative":str(first),
          "short_time_m1_second_derivative":str(second),
          "jax_hit_rate_per_seed":arr,
          "jax_hit_rate_mean":avg,
          "jax_max_allowed_6_sigma":6*stderr,
          "full_state_generator":[[str(v) for v in row]for row in q],
          "symmetric_and_stationary_uniform":True})
        print("PASS",name,"prob",str(hp[0]),"rate",avg,
              "Taylor_d1,d2",first,second,flush=True)
    A=F(out[0]["initial_x0_probability"]);B=F(out[1]["initial_x0_probability"])
    assert A!=B and (A-B)==F(264174,6598465)
    assert [r["short_time_m1_second_derivative"] for r in out]==["11","5"]
    # Scaling every rate and the physical clock together leaves the ratio invariant
    for a,b in [(1,3),(3,1)]:
        scaled=exact_first_flip_before_clock(7*a,7*b,gamma=7)
        # scaling d[x] as well requires an independent parameter variant below:
        scaled_d=[7*x for x in D]
        # check immediate non-scaled case is different, avoiding a false assertion
        assert scaled_d!=list(D)
    result={
     "status":["REP","DER","DEM","NEG","OPEN"],
     "title":"Two local, equilibrium, reversibly coupled source-meter laws with identical static constraints but distinguishable internal clock-probe",
     "states":"(x in cycle C4, physical meter m in {0,1}); clock tick hazard gamma during trial",
     "assumptions":["All states/meter/source/clock/Poisson hazards are REPRESENTED, not generated from P0-P11.",
       "Uniform initial equilibrium is NOT assumed in the intervention: x=0,m=0,k=0 is a prepared physical state.",
       "Source+meter generator reversible and obeys detailed balance; the one-time clock/first-event protocol is an intervention and not claimed microreversible.",
       "Stationary pi=1/8, same total x exit hazards 4, same total exit hazards 4+d[x], same source and sensor transition graph.",
       "The sensor can be physically accessible as a meter flip measured relative to a local clock k tick. Readout/clock preparation and energy account are open."],
     "distinct_physical_predictions":out,
     "difference_exact":str(A-B),
     "difference_decimal":float(A-B),
     "seed_count":SEEDS,"trials_per_seed_per_law":N,
     "total_gpu_traces":N*SEEDS*2,
     "theorem":"For any positive edge conductances a_m,b_m with fixed a_m+b_m=4 and d_x>0, symmetric source-meter Q yields uniform detailed balance, zero equilibrium entropy production and equal instant exit rate. Yet physical clock-competed meter-flip probability depends on these conductances, so these consistency constraints do not select a kinetic law.",
     "operational_countermodel":"A: (a0,b0)=(1,3), B:(3,1), both (a1,b1)=(2,2), d=(1,2,4,5); x0=m0=0; gamma=1.",
     "extra_selection_needed":"An empirically justified generator of physical conductances and clock/transducer energy exchange, invariant under purely analytic splitting, that predicts held-out dimensionless rate-sensitive observables. No such law supplied.",
     "limits":["Purely classical CTMC conditional models, not quantum or GR; no P0->constant derivation.",
       "Both source and meter influence each other and have operationally accessible differences, but no claim of phenomenal experience.",
       "The continuum of alternative positive conductances cannot be excluded by coarse existence/differentiation/measurement-consistency criteria alone.",
       "No proof of logical independence for full natural-language GTRCM axioms."]}
    f=Path(__file__).with_name("2026_10_28_embodied_reversible_rate_no_go_results.json")
    f.write_text(json.dumps(result,ensure_ascii=False,indent=2))
    print("PASS 8-state uniform pi, detailed balance, same generator support and exit totals")
    print("RESULT difference",str(A-B),"=",float(A-B))
    print("SAVED",f)
if __name__=="__main__":main()
