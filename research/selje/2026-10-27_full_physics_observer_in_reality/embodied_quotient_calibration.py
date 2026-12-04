#!/usr/bin/env python3
"""Selje: reversible embodied observer quotient; exact calibration counterexample.
All primitive bits, local gates and event steps are selected REP, not GEN.
"""
import itertools,json,math
from pathlib import Path
from collections import defaultdict
import jax,jax.numpy as jnp

def F(s):
    x,r,m,c,z=s; u=m^c
    return (x^u,r,u,c^u,z)
def Fi(s):
    xp,r,mp,cp,z=s
    return (xp^mp,r,cp,cp^mp,z)
def P(s):
    x,r,m,c,z=s
    return (x,r,m^x^r,c,z^m)
def Pi(s):
    x,r,mp,c,zp=s; m=mp^x^r
    return (x,r,m,c,zp^m)
def error(s): return s[0]^s[1]^s[3]
def H(rows,indexes):
    d=defaultdict(int)
    for (e,c,mp,zp) in rows: d[tuple((e,c,mp,zp)[i] for i in indexes)]+=1
    total=len(rows)
    return -sum(v/total*math.log2(v/total) for v in d.values())
def MI(rows):
    return H(rows,(0,))+H(rows,(1,2,3))-H(rows,(0,1,2,3))
def main():
    all_worlds=list(itertools.product((0,1),repeat=5))
    for s in all_worlds:
        assert Fi(F(s))==s and F(Fi(s))==s
        assert Pi(P(s))==s and P(Pi(s))==s
        assert error(F(s))==error(s)
        x,r,m,c,z=s; new=F(s)
        assert (new[3],new[2])==(m,m^c)
    traces=defaultdict(set)
    for s in all_worlds:
        v=s; record=[(v[3],v[2])]
        for t in range(50):
            v=F(v);record.append((v[3],v[2]))
        traces[tuple(record)].add(error(s))
    assert len(traces)==4 and all(v=={0,1} for v in traces.values())
    probe={}
    for prepared in (True,False):
        ww=[(x,r,m,c,z) for x,r,m,c in itertools.product((0,1),repeat=4)
            for z in ((0,) if prepared else (0,1))]
        rows=[]
        for s in ww:
            xp,rp,mp,cp,zp=P(s)
            if prepared:assert (cp^mp^zp)==error(s)
            rows.append((error(s),cp,mp,zp))
        information=MI(rows)
        assert abs(information-(1 if prepared else 0))<1e-12
        probe["prepared" if prepared else "unknown"]=information
    for c,m in itertools.product((0,1),repeat=2):
        c0,m0=c,m
        orbit=set()
        for _ in range(3):
            orbit.add((c,m));c,m=m,m^c
        assert (c,m)==(c0,m0)
        if (c0,m0)!=(0,0):assert len(orbit)==3
    # Independent vectorized JAX CUDA comparison of invariance.
    n=1<<20
    s=jax.random.bernoulli(jax.random.PRNGKey(48053),.5,(n,5))
    x,r,m,c,z=[s[:,i] for i in range(5)]
    u=jnp.logical_xor(m,c)
    ep=jnp.logical_xor(c,jnp.logical_xor(x,r))
    xp=jnp.logical_xor(x,u);cp=jnp.logical_xor(c,u)
    assert bool(jnp.all(ep==jnp.logical_xor(cp,jnp.logical_xor(xp,r))))
    assert bool(jnp.all(cp==m))
    assert bool(jnp.all(u==jnp.logical_xor(m,c)))
    out={"status":["REP","DER","DEM","NEG","OPEN"],
      "new_model":"F(x,r,m,c,z): u=m xor c; (x',r',m',c',z')=(x xor u,r,u,c xor u,z)",
      "exact_reversible_state_count":32,
      "derived_autonomous_internal_quotient":"(c',m')=(m,m xor c)",
      "hidden_calibration_error":"e=c xor x xor r conserved by F",
      "internal_trace_classes":len(traces),
      "each_internal_trace_has_both_errors":True,"tested_steps":50,
      "probe":"P: z'=z xor m; m'=m xor x xor r; everything else unchanged",
      "calibration_information_bits":probe,"jax_devices":str(jax.devices()),"jax_batch":n,
      "interpretation":"An internally closed observer trace can remain wrong about its reference forever; physical source probe plus blank witness distinguishes the mismatch",
      "limits":"Finite XOR machinery, bits, event protocol, preparation, and access roles all assumed; mathematical REP not real physics or consciousness."}
    path=Path(__file__).with_name("embodied_quotient_calibration_results.json")
    path.write_text(json.dumps(out,indent=2))
    print("PASS exhaustive reversible maps 32, 50-step internal histories, four trace classes")
    print("CALIBRATION",probe,"JAX_GPU",str(jax.devices()),"N",n)
    print("SAVED",path)
if __name__=="__main__":main()
