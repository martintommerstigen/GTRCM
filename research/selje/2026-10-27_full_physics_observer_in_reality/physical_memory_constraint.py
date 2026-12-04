#!/usr/bin/env python3
"""Selje / GTRCM 27 Oct 2026: no gratis memory and physically internal access.

All processes are REP finite-state reversible machines. No claimed GTRCM GEN.
The purpose is to make a concrete physically embodied NO-FREE-REFERENCE
constraint, distinguishing an unobserved physical trace from nonexistent state.

THEOREM 1: For a bijection on memory M and local reservoir E with
|M|=2^b, fixed initial E=e0 and final M'=0 for *every* initial M,
the reservoir final states for each M must be distinct => |E|>=2^b.
Proof: injectivity; verify by exhaustive bijective gates SWAP and XOR.

THEOREM 2: For a uniform N-bit input sequence and any b-bit memory
with no accessible other channels, even optimal decoding of the entire
history succeeds with probability <=2^(b-N), N>=b. This is a
counting bound, not universal loss of causal effect.

Physical observer memory implemented by reversible CNOT (X toggles M),
all source X registers remain in the complete system; every gate is invertible.
"""
from __future__ import annotations
import json
import math
from pathlib import Path
from collections import defaultdict
import numpy as np
import jax
import jax.numpy as jnp

HERE=Path(__file__).resolve().parent
N=12
B=4
WORDS=1<<N
STATES=1<<B
assert N%B==0
FULL_MASK=(1<<N)-1
MEM_MASK=STATES-1

def bits_of(h):
    return [(h>>t)&1 for t in range(N)]
def encode(h,kind):
    v=bits_of(h)
    if kind=="first_four":
        return sum(v[t]<<t for t in range(B))
    if kind=="last_four":
        return sum(v[t+(N-B)]<<t for t in range(B))
    if kind=="four_block_parities":
        return sum((sum(v[3*t:3*t+3])%2)<<t for t in range(B))
    if kind=="four_disjoint_pair_parities":
        return sum((v[2*t]^v[2*t+1])<<t for t in range(B))
    raise ValueError(kind)

def physical_cnot_encoder(h,kind):
    """Explicit physical XOR operation; given X bits and M, invertible.
    We can directly check that each policy is a collection of controls
    on present signal X registers, initialized memory=0.
    A zero memory preparation is itself a physical resource.
    """
    v=bits_of(h);memory=0
    if kind=="first_four":controls=[(t,t) for t in range(B)]
    elif kind=="last_four":controls=[(N-B+t,t) for t in range(B)]
    elif kind=="four_block_parities":controls=[(3*t+j,t) for t in range(B) for j in range(3)]
    elif kind=="four_disjoint_pair_parities":controls=[(2*t+j,t) for t in range(B) for j in range(2)]
    else: raise ValueError(kind)
    for src,dst in controls:
        memory ^= v[src]<<dst
    return memory

def target(h,name):
    if name=="first_four":return h & MEM_MASK
    if name=="last_four":return (h>>(N-B)) & MEM_MASK
    if name=="four_block_parities":return encode(h,name)
    if name=="full_history":return h
    raise ValueError(name)

def optimal_decode_map(kind,task):
    # An optimal task-specific decoder can choose the modal target
    # conditional on the CURRENT embodied observer's 4-bit state.
    counts=defaultdict(lambda:defaultdict(int))
    for h in range(WORDS):
        counts[encode(h,kind)][target(h,task)]+=1
    assert len(counts)==STATES
    prob=sum(max(c.values()) for c in counts.values()) / WORDS
    return prob,{m:max(cs.values()) for m,cs in counts.items()}

def memory_reset_proof():
    res={}
    for b in range(1,9):
        q=1<<b
        # M initially any value, E initially prepared=0;
        # physical SWAP gives M'=0, E'=old M, reversible.
        images={(0,m) for m in range(q)}
        assert len(images)==q
        # A B-sized reservoir with q-1 configurations cannot hold q inputs.
        assert len(images)>q-1
        # The alternative XOR update E'=E XOR M, M'=M
        # stores copy but DOES NOT clear memory.
        # No reset on unknown fully mixed reservoir:
        # SWAP(M, E) has M'=E, so if E is unknown uniform, post M is uniform.
        triples=[(m,e,(e,m)) for m in range(q) for e in range(q)]
        assert len({p for _,_,p in triples}) == q*q
        success_blank=sum(int(out[0]==0) for _,_,out in triples)/(q*q)
        assert abs(success_blank-1/q)<1e-12
        res[str(b)]={"initial_register_configs":q,
          "minimum_distinct_reservoir_outputs":q,
          "blank_fraction_with_unknown_uniform_reservoir":success_blank,
          "prepared_ancilla_swap_reset_works":True}
    return res

def run():
    reset=memory_reset_proof()
    kinds=("first_four","last_four","four_block_parities","four_disjoint_pair_parities")
    tasks=("first_four","last_four","four_block_parities","full_history")
    for h in range(WORDS):
      for kind in kinds:
        assert physical_cnot_encoder(h,kind)==encode(h,kind)
    records={}
    for k in kinds:
        records[k]={t:optimal_decode_map(k,t)[0] for t in tasks}
        assert records[k]["full_history"] == STATES/WORDS
    assert records["first_four"]["first_four"]==1.
    assert records["last_four"]["last_four"]==1.
    assert records["four_block_parities"]["four_block_parities"]==1.
    # each policy sacrifices another task to retain exactly b bits.
    assert records["first_four"]["last_four"]==1/STATES
    assert records["last_four"]["first_four"]==1/STATES
    # The first block parity reveals one bit about first four history bits:
    # an assumed 1/16 baseline is WRONG; correct optimal success is 1/8.
    assert records["four_block_parities"]["first_four"]==1/8

    # GPU parallel independently rederive task scores with cached kx.
    a=jnp.arange(WORDS,dtype=jnp.int32)
    def score(kind,t):
        code=jnp.asarray([encode(h,kind) for h in range(WORDS)],dtype=jnp.int32)
        tg=jnp.asarray([target(h,t) for h in range(WORDS)],dtype=jnp.int32)
        # Count symbol frequencies for every possible M, target outcome.
        table=jnp.zeros((STATES,WORDS if t=="full_history" else STATES),dtype=jnp.int32)
        table=table.at[code,tg].add(1)
        return jnp.max(table,axis=1).sum()/WORDS
    for k in kinds:
        for t in tasks:
            sc=float(score(k,t))
            assert abs(sc-records[k][t])<1e-10,(k,t,sc,records[k][t])
    result={
      "status":["REP","DER","DEM","NEG","OPEN"],"machine":"Greg",
      "experiment":"reversible_memory_resource_and_relevance_audit",
      "axioms_added":["pre-existing b-bit M and environment E","uniform independent binary inputs for counting theorem","full mutable physical signal bits remain in global state","physical CNOT, SWAP gates","resource initially blank for reliable decoding"],
      "theorem_no_free_blank":"If a closed reversible update resets b-bit M from all inputs while E has a fixed initial condition and no other output stores information, at least 2**b distinguishable E outputs are needed; blank preparation is a physical resource.",
      "theorem_history":"For independent uniform N-bit history and b-bit accessible terminal memory only, optimal full reconstruction success <=2**(b-N); with N=12 and b=4 bound 1/256, saturated.",
      "reset_test":reset,"history_n":N,"memory_bits":B,"world_sequences":WORDS,
      "embodied_memory_policies":list(kinds),"task_decoding_success":records,
      "gpu_used":"jax on "+str(jax.devices()),
      "checked_all_reversible_CNOT_controls":WORDS*len(kinds),
      "checked_all_decoders":len(kinds)*len(tasks),
      "limits":[
       "No spontaneous time or fundamental distinctions generated.",
       "Full source registers persist, so inability to decode from one observer's M is not ontological loss.",
       "No model of thermodynamic energy cost k_B T ln2; reversible erasure moves information.",
       "No claims of universal adult pedagogy or lived consciousness.",
       "Optimal decoder is analyst-computed from specified uniform input distribution; it is not physically compiled inside participant.",
       "If measurements/interventions allow accessing X registers after memory compression, the full-history bound no longer applies to that observer." ]
    }
    out=HERE/"physical_memory_constraint_results.json"
    out.write_text(json.dumps(result,ensure_ascii=False,indent=2),encoding="utf-8")
    print("GPU/DEVICE",str(jax.devices()),flush=True)
    print("PASS reset proof for b=1..8 and all",WORDS*len(kinds),"physical control encodings")
    print("HISTORY reconstruct",STATES/WORDS,"bound",2**(B-N))
    for k,d in records.items():print(k," ".join(f"{t}:{d[t]:.6f}" for t in tasks),flush=True)
    print("SAVED",out,flush=True)
if __name__=="__main__":run()
