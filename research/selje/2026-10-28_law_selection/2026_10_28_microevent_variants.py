#!/usr/bin/env python3
from pathlib import Path
from itertools import product
import json
def succ(n,prev,cur):
    left=(cur-1)%n
    return (cur+1)%n if prev==left else left
def step(s,n,mask):
    prev,cur,b,w=s
    nxt=succ(n,prev,cur)
    b=list(b);w=list(w)
    if w[cur]:b[cur],b[nxt]=b[nxt],b[cur]
    idx=(b[cur]<<1)|b[nxt]
    w[cur]^=(mask>>idx)&1
    return (cur,nxt,tuple(b),tuple(w))
def undo(s,n,mask):
    cur,nxt,b,w=s
    prev=succ(n,nxt,cur)
    b=list(b);w=list(w)
    idx=(b[cur]<<1)|b[nxt]
    w[cur]^=(mask>>idx)&1
    if w[cur]:b[cur],b[nxt]=b[nxt],b[cur]
    return (prev,cur,tuple(b),tuple(w))
def permute(s,n,k,refl):
    prev,cur,b,w=s
    tr=lambda x:(k-x)%n if refl else (k+x)%n
    bb=[0]*n;ww=[0]*n
    for i in range(n):bb[tr(i)]=b[i];ww[tr(i)]=w[i]
    return (tr(prev),tr(cur),tuple(bb),tuple(ww))
def worlds(n):
    for cur in range(n):
        for prev in ((cur-1)%n,(cur+1)%n):
            for b in product((0,1),repeat=n):
                for w in product((0,1),repeat=n):
                    yield (prev,cur,b,w)
def main():
    records=[];checked=0;sym_checked=0
    for n in (3,4,5):
        universe=list(worlds(n))
        for mask in range(16):
            seen=set()
            for s in universe:
                t=step(s,n,mask)
                assert undo(t,n,mask)==s
                assert sum(s[2])==sum(t[2])
                assert t not in seen
                seen.add(t);checked+=1
            assert len(seen)==len(universe)
            if n<=4:
                for s in universe:
                    for k in range(n):
                        for ref in (False,True):
                            assert step(permute(s,n,k,ref),n,mask)==permute(step(s,n,mask),n,k,ref)
                            sym_checked+=1
        records.append({"cycle_vertices":n,"full_states":len(universe),"admissible_laws":16,"two_way_coupled_nonconstant_witness_laws":14})
        print("PASS",n,"states",len(universe),"16 local micro-laws",flush=True)
    data={"status":["REP","DER","DEM","NEG","OPEN"],
      "theorem":"16 distinct Boolean local witness updates generate 16 reversible equivariant excitation-conserving source+observer microevent laws on same state space; 14 source-sensitive.",
      "specified_inputs":["cycle graph","oriented active incidence","source binary registers","physical observer registers","chosen SWAP and witness XOR"],
      "physical_rule":"Witness-controlled source SWAP on next actual contact; then current witness XOR f(post-swap source endpoint bits) where f ranges over 16 Boolean maps; contact advances.",
      "all_fullstate_inverses":checked,"full_dihedral_equivariance_checks":sym_checked,"records":records,
      "negative":"Locality, conserved source sum, invertibility, symmetry and two-way observer participation do not pick one source-witness function f.",
      "open":["graph, bits and physically active edge origin","F-selection","quantum nonlocal Bell correlations","Lorentz/GR","actual local clock","Standard Model"]}
    p=Path(__file__).with_name("2026_10_28_microevent_variants_results.json")
    p.write_text(json.dumps(data,indent=2))
    print("PASS",checked,"inverse checks",sym_checked,"equivariance checks")
    print("SAVED",p)
if __name__=="__main__":main()
