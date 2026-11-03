#!/usr/bin/env python3
"""Roger R34 — graph symmetry forbids choosing a distinguished physical rewire
without an operative asymmetry, even when the 2-switch family is allowed.

K3,3 has 72 automorphisms and 18 valid degree-preserving two-edge rewires
to connected nonbipartite realizations. Those 18 switches form one orbit
under the full graph automorphism group: a deterministic equivariant
selector from an exactly symmetric current state cannot choose one.

Exhaustively evaluate all 2^6 node-bit and 2^9 mediator-bit arrangements.
Node bits alone NEVER single out a symmetry-allowed unique rewire; physical
mediator patterns sometimes do. Existence of an invariant rewire does not
provide the actual physical event scheduler.
"""
from itertools import permutations,combinations
from collections import Counter
import json

V=6
A=(0,1,2);B=(3,4,5)
EDGES=tuple((a,b) for a in A for b in B)
EI={e:i for i,e in enumerate(EDGES)}
NBIT=1<<V;MBIT=1<<len(EDGES)
def ekey(a,b):return (a,b) if a<b else (b,a)

def automorphisms():
    out=[]
    for p in permutations(range(V)):
        if {ekey(p[a],p[b]) for a,b in EDGES}!=set(EDGES):continue
        edgeperm=tuple(EI[ekey(p[a],p[b])] for a,b in EDGES)
        out.append((p,edgeperm))
    assert len(out)==72
    return out

def rewires():
    entries=[]
    for e1,e2 in combinations(EDGES,2):
        if len(set(e1+e2))!=4:continue
        asites=tuple(sorted({e1[0],e2[0]}))
        bsites=tuple(sorted({e1[1],e2[1]}))
        new=(asites,bsites)
        old=tuple(sorted((e1,e2)))
        entries.append((old,new))
    assert len(entries)==18
    return tuple(entries)

def transform_mask(p,mask):
    return sum(1<<p[i] for i in range(len(p)) if mask>>i&1)

def main():
    autos=automorphisms();moves=rewires()
    lookup={m:i for i,m in enumerate(moves)}
    fixed_masks=[]
    for p,ep in autos:
        fixed=0
        for idx,(old,new) in enumerate(moves):
            old2=tuple(sorted(ekey(p[a],p[b]) for a,b in old))
            new2=tuple(sorted(ekey(p[a],p[b]) for a,b in new))
            tgt=lookup[(old2,new2)]
            if tgt==idx:fixed|=1<<idx
        fixed_masks.append(fixed)
    # All 18 candidate rewires are symmetry-equivalent.
    reach={0};todo=[0]
    for idx in todo:
        old,new=moves[idx]
        for p,ep in autos:
            old2=tuple(sorted(ekey(p[a],p[b]) for a,b in old))
            new2=tuple(sorted(ekey(p[a],p[b]) for a,b in new))
            nxt=lookup[(old2,new2)]
            if nxt not in reach:reach.add(nxt);todo.append(nxt)
    assert len(reach)==18

    node_actions=[[transform_mask(p,n) for n in range(NBIT)] for p,e in autos]
    med_actions=[[transform_mask(ep,m) for m in range(MBIT)] for p,ep in autos]
    state_count=0
    support=Counter();stabilizers=Counter()
    only_node_fixed=0;nodeonly_example=None
    example_yes=None;uniform_source_yes=None
    min_mediators_nonzero=10
    node_stabilizer_actions=[]
    for n in range(NBIT):
        relevant=[i for i in range(72) if node_actions[i][n]==n]
        node_stabilizer_actions.append(relevant)
        invariant=(1<<18)-1
        for i in relevant:invariant&=fixed_masks[i]
        if invariant: only_node_fixed+=1;nodeonly_example=n
        for m in range(MBIT):
            live=[i for i in relevant if med_actions[i][m]==m]
            assert len(live)>=1
            invariant_mask=(1<<18)-1
            for i in live:invariant_mask&=fixed_masks[i]
            count=invariant_mask.bit_count()
            support[count]+=1
            stabilizers[len(live)]+=1
            if count:
                min_mediators_nonzero=min(min_mediators_nonzero,m.bit_count())
                if example_yes is None:example_yes=(n,m,count,len(live),int(invariant_mask&-invariant_mask).bit_length()-1)
                if n in (0,63) and uniform_source_yes is None:
                    uniform_source_yes=(n,m,count,len(live))
            state_count+=1
    assert state_count==NBIT*MBIT==32768
    assert only_node_fixed==0
    assert support[0]>0 and sum(v for k,v in support.items() if k)>0
    assert example_yes is not None
    assert uniform_source_yes is not None
    assert min_mediators_nonzero>0
    assert min_mediators_nonzero<=3
    # Uniform node and uniform mediators: full graph automorphism group,
    # so no individual switch is invariant.
    for n,m in ((0,0),(63,0),(0,511),(63,511)):
        live=[i for i in node_stabilizer_actions[n] if med_actions[i][m]==m]
        assert len(live)==72
        x=(1<<18)-1
        for i in live:x&=fixed_masks[i]
        assert x==0

    print(json.dumps({
       "status":"REP/DER/DEM/NEG; finite equivariant-choice theorem",
       "graph":"K3,3",
       "automorphism_group_size":len(autos),
       "possible_single_two_edge_rewires":len(moves),
       "all_rewires_same_automorphism_orbit":True,
       "all_physical_node_mediator_states":state_count,
       "node_bit_patterns_allowing_an_equivariant_unique_rewire_without_mediator_structure":only_node_fixed,
       "full_states_with_zero_invariant_rewires":support[0],
       "full_states_with_at_least_one_invariant_rewire":state_count-support[0],
       "fixed_rewire_count_histogram":dict(sorted(support.items())),
       "stabilizer_size_histogram":dict(sorted(stabilizers.items())),
       "minimum_nonzero_mediator_bits_sufficing_in_some_state":min_mediators_nonzero,
       "example_with_physical_mediator_asymmetry":example_yes,
       "example_even_with_uniform_node_bits":uniform_source_yes,
       "meaning":"Graph-symmetric rule cannot select one named local rewiring from an exactly physically symmetric K3,3 world. Mediator history can break that effective symmetry, but no event is forced by merely being allowed.",
       "not_generated":"why physical mediator bits become asymmetric, whether a definite event is selected, how to measure and pay for the selected joint rewire"
    },indent=2,ensure_ascii=False))
    print("R34 SYMMETRY OF SELF-REWIRE EXACT PASS")

if __name__=="__main__":main()
