#!/usr/bin/env python3
"""Riss R18: operational three-face loop witness and irreducible gauge ambiguity.

Finite deterministic MODEL (REP/DEM/NEG), not a measurement of nature.
The only observable hidden-state coordinate is z = x XOR q.
Two models S (source changes) and M (meter changes and Q transfers)
have identical observations for *every* finite circuit over the chosen repertoire.

The three-face loop A -> B -> C -> A has observable Z2 holonomy;
one mode reveals the preparation at B and changes the later A response.
Holonomy is invariant under local frame relabellings, but does not
identify which hidden subsystem changed. Pure Python standard library.
"""
from itertools import product, permutations
from collections import Counter

ACTIONS=("P0","P1","AB","B0","B1","CA","Q","R")


def step(model, hidden, action):
    x,q=hidden
    z=x^q
    if action in ("P0","P1"):
        p=int(action[-1])
        return ((p,0) if model=="S" else (0,p)),"prep_ack"
    if action=="AB":
        return hidden,"ab_ack"
    if action=="B0":
        # The reference contact reports the incoming z without changing it.
        return hidden,z
    if action=="B1":
        # Target contact reports incoming z, then alters its future response.
        return ((x^1,q) if model=="S" else (x,q^1)),z
    if action=="CA":
        return hidden,"ca_ack"
    if action=="Q":
        # Lodd's B': Q moves q into x rather than acting as a certified q-reset.
        return ((x,0) if model=="S" else (x^q,0)),"q_ack"
    if action=="R":
        return hidden,z
    raise ValueError(action)


def run(model, actions):
    hidden=(0,0)
    output=[]
    for a in actions:
        hidden, token=step(model,hidden,a)
        output.append(token)
    return tuple(output),hidden


def edge_frames(edges, gauges):
    # directed A->B, B->C, C->A; coordinates b_i'=b_i XOR gauge_i
    a,b,c=gauges
    u,v,w=edges
    return (u^a^b, v^b^c, w^c^a)


def holonomy(edges):
    return edges[0]^edges[1]^edges[2]


def tv_pointmass(a,b):
    # TV between deterministic distributions; different support => one.
    return int(a!=b)


def circuits(mode,p):
    # B0 and B1 both report the same initial bit (the probe reveals the prep).
    return ("P"+str(p),"AB",mode,"CA","R")


def main():
    counter=Counter()
    # Complete enumeration: 1+8+...+8^5 = 37449 entire circuits.
    for n in range(6):
        for word in product(ACTIONS,repeat=n):
            obs_s,hs=run("S",word)
            obs_m,hm=run("M",word)
            assert obs_s==obs_m,word
            assert hs[0]^hs[1]==hm[0]^hm[1]
            counter["observable_alias_histories"]+=1
    assert counter["observable_alias_histories"]==37449
    # Inductive all-word proof: both projected steps depend solely on z.
    for model in ("S","M"):
        for x,q in product((0,1),repeat=2):
            if model=="S" and q!=0:
                continue  # unreachable from the specified initial state
            for a in ACTIONS:
                updated,token=step(model,(x,q),a)
                z=x^q
                expected=(int(a[-1]) if a in ("P0","P1")
                          else z^1 if a=="B1" else z)
                assert updated[0]^updated[1]==expected
                if a=="R" or a in ("B0","B1"):
                    assert token==z
                counter["quotient_step_checks"]+=1
    # Main witness: same B readout, different A-after-circuit outcomes.
    for model in ("S","M"):
        for p in (0,1):
            passive, hp=run(model,circuits("B0",p))
            active, ha=run(model,circuits("B1",p))
            assert passive[2]==active[2]==p  # B record is informative
            assert passive[-1]==p and active[-1]==p^1
            assert tv_pointmass(passive[-1],active[-1])==1
            counter["operational_witness_cases"]+=1
    # Repeating the same twist twice restores the reference response.
    for model in ("S","M"):
        for p in (0,1):
            two=("P"+str(p),"AB","B1","CA","AB","B1","CA","R")
            observation,_=run(model,two)
            assert observation[-1]==p
            assert observation[2]==p and observation[5]==p^1
            counter["double_loop_controls"]+=1
    # Information I(P; Y_B)=1 bit for equiprobable P in both variants.
    for model in ("S","M"):
        assert [run(model,circuits("B1",p))[0][2] for p in (0,1)]==[0,1]
        counter["information_checks"]+=1
    passive_edges=(0,0,0)
    active_edges=(0,1,0)
    assert holonomy(passive_edges)==0 and holonomy(active_edges)==1
    # Gauge freedom at each of the three contact interfaces.
    for g in product((0,1),repeat=3):
        transformed0=edge_frames(passive_edges,g)
        transformed1=edge_frames(active_edges,g)
        assert holonomy(transformed0)==0
        assert holonomy(transformed1)==1
        assert holonomy(transformed0)^holonomy(transformed1)==1
        counter["three_face_gauge_checks"]+=1
    # Arbitrary renamings of four hidden-state labels cannot change
    # operation-circuit statistics if preparations/effects are transformed too.
    hidden_states=list(product((0,1),repeat=2))
    index={s:i for i,s in enumerate(hidden_states)}
    test_words=[(),("P0","AB","B1","CA","R"),
                ("P1","B1","Q","R"),
                ("P1","B0","B1","Q","B1","R"),
                ("P0","B1","B1","Q","B0","R")]
    for perm in permutations(range(4)):
        renamed={s:hidden_states[perm[index[s]]] for s in hidden_states}
        inverse={v:k for k,v in renamed.items()}
        for word in test_words:
            state=renamed[(0,0)]
            trace=[]
            for action in word:
                prev=inverse[state]
                updated,token=step("M",prev,action)
                state=renamed[updated]
                trace.append(token)
            assert tuple(trace)==run("M",word)[0]
            counter["arbitrary_hidden_coordinate_relabellings"]+=1
    # Neither readout alone nor loop twist alone establishes both effects.
    assert run("S",("P0","AB","B0","CA","R"))[0][-1]==0
    assert run("S",("P0","AB","B1","CA","R"))[0][-1]==1
    assert run("S",("P1","AB","B1","CA","R"))[0][2]==1
    counter["negative_controls"]+=3
    print("RISS R18: ALL CHECKS PASS")
    for k in sorted(counter):
        print(f"  {k}: {counter[k]}")
    print("  P(0 or 1) at B: 1-bit information (balanced inputs)")
    print("  active/passive final-readout TV: 1 for each input")
    print("  three-face loop holonomy: passive 0, active 1, under 8 frame choices")
    print("  Model S vs Lodd B'-style M: indistinguishable for EVERY circuit by induction")
    print("  No inference that the causal change belongs to x or q.")

if __name__=="__main__":
    main()
