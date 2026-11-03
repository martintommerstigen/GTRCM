#!/usr/bin/env python3
"""Roger R22 — exact closed dynamics of gauge-invariant pair correlations.

Builds on Eik's reversible F, Roger R18 integer occupancy and R20 polarity
gauge. Requires R21's EXTRA compound two-event swap Poisson scheduler.
For every graph the physically polarity-independent observables
C_ij = E[(2a_i-1)(2a_j-1)] satisfy a closed two-particle exclusion equation.
All local state identities checked exhaustively on EVERY labelled simple
graph up to five vertices, with no independent-particle approximation.
"""
from itertools import combinations
from collections import defaultdict
import json

def bit_spin(x,i):return 1 if (x>>i)&1 else -1
def pair(x,i,j):return bit_spin(x,i)*bit_spin(x,j)
def swap(x,i,j):
    if ((x>>i)^(x>>j))&1:x^=(1<<i)|(1<<j)
    return x
def check_graph(V,edges):
    weighted=tuple((i,j,(n%3)+1) for n,(i,j) in enumerate(edges))
    pairs=tuple(combinations(range(V),2))
    # Verify the observable identity separately at every pure microstate;
    # linearity then proves it for EVERY possibly correlated source mixture.
    for x in range(1<<V):
        compliment=x^((1<<V)-1)
        assert all(pair(x,i,j)==pair(compliment,i,j) for i,j in pairs)
        for i,j in pairs:
            lhs=sum(w*(pair(swap(x,a,b),i,j)-pair(x,i,j))
                    for a,b,w in weighted)
            rhs=0
            for a,b,w in weighted:
                if a==i and b!=j:rhs+=w*(pair(x,b,j)-pair(x,i,j))
                if b==i and a!=j:rhs+=w*(pair(x,a,j)-pair(x,i,j))
                if a==j and b!=i:rhs+=w*(pair(x,i,b)-pair(x,i,j))
                if b==j and a!=i:rhs+=w*(pair(x,i,a)-pair(x,i,j))
            assert lhs==rhs,(V,edges,x,i,j,lhs,rhs)

    # Check all N-particle vertex sectors: total integer occupancy and all
    # polarity-invariant correlations change consistently under swap events.
    for x in range(1<<V):
        N=x.bit_count()
        for i,j in edges:
            assert swap(x,i,j).bit_count()==N
    return len(pairs)*(1<<V),len(edges)*(1<<V)

def eik_F(x,m,i,j):
    d=((x>>i)^(x>>j))&1
    if d:
        if m:x^=(1<<i)|(1<<j)
        m^=1
    return x,m

def nonclosure_negative():
    # Same node state and all node-only XOR observations, but two physical
    # mediator states imply different next relative pair response under F.
    source=0b110       # (a0,a1,a2)=(0,1,1)
    initial=pair(source,0,2)
    no_swap,_=eik_F(source,0,0,1)
    yes_swap,_=eik_F(source,1,0,1)
    assert initial==-1 and pair(no_swap,0,2)==-1
    assert pair(yes_swap,0,2)==+1
    return {"source_bits":"011 indexed low-to-high","pair_0_2_before":initial,
            "pair_after_F_when_m0":pair(no_swap,0,2),
            "pair_after_F_when_m1":pair(yes_swap,0,2)}

def main():
    graphs=0;pair_checks=0;edge_checks=0
    for V in range(1,6):
        allowed=tuple(combinations(range(V),2))
        for mask in range(1<<len(allowed)):
            edges=tuple(e for idx,e in enumerate(allowed) if (mask>>idx)&1)
            pc,ec=check_graph(V,edges)
            graphs+=1;pair_checks+=pc;edge_checks+=ec
    assert graphs==1099
    negative=nonclosure_negative()
    print(json.dumps({
       "status":"REP/conditional DER/exact DEM/NEG, not physical GEN",
       "all_simple_labelled_graphs_V_le_5":graphs,
       "pointwise_pair_observable_identities_checked":pair_checks,
       "state_edge_conservation_checks":edge_checks,
       "pair_observable":"C_ij=E[(2a_i-1)*(2a_j-1)]",
       "exact_two_particle_equation":
       "d C_ij/dt = sum_(k~i,k!=j) w_ik(C_kj-C_ij) + sum_(k~j,k!=i) w_jk(C_ik-C_ij)",
       "no_molecular_chaos_or_independence_assumption":True,
       "gauge_invariant_under_global_bit_complement":True,
       "R20_polarity_anchor_not_required_for_pair_response":True,
       "single_F_mediator_hidden_nonclosure":negative,
       "caveat":"Requires physically scheduled F^2 compound events; spontaneous single F on full mediator world does not generally close on vertex-only pair responses."
    },indent=2,ensure_ascii=False))
    print("R22 EXACT GAUGE-INVARIANT TWO-POINT CLOSURE PASS")
if __name__=="__main__":main()
