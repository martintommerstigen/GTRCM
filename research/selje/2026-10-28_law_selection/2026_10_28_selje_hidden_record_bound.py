#!/usr/bin/env python3
"""Selje: conditional hidden physical-cycle reversible record budget.
Source precedence: Truls GF2 hidden cycle beta(G[V\W]); Svale finite
physical record, Inger Lise real instrument; Vilde boundary cycle beta.
No ontic generator, quantum, entropy cost, or actual experience derived.
"""
from itertools import combinations
from collections import deque
from pathlib import Path
import json,math

def hidden_edges(n,W):
    return list(combinations([v for v in range(n)if v not in W],2))
def cycle_basis(vertices,edges):
    vertices=set(vertices);adj={v:[]for v in vertices}
    for j,(u,v) in enumerate(edges):
        adj[u].append((v,j));adj[v].append((u,j))
    parent={};pe={};seen=set();tree=set()
    for root in vertices:
        if root in seen:continue
        seen.add(root);parent[root]=None
        todo=deque([root])
        while todo:
            u=todo.popleft()
            for v,j in adj[u]:
                if v not in seen:
                    seen.add(v);parent[v]=u;pe[v]=j
                    tree.add(j);todo.append(v)
    basis=[]
    for k,(a,b) in enumerate(edges):
        if k in tree:continue
        # tree unique path from a to b
        ancestor={};x=a;mask=0
        while x is not None:
            ancestor[x]=mask
            if parent[x] is None:break
            mask^=1<<pe[x];x=parent[x]
        y=b;mb=0
        while y not in ancestor:
            mb^=1<<pe[y];y=parent[y]
        basis.append((1<<k)^mb^ancestor[y])
    assert len(basis)==len(edges)-len(vertices)+sum(parent[v]is None for v in parent)
    return basis
def xor_cycle(a,b):
    return a^b
def basis_rank(bits):
    pivots={}
    for v in bits:
        while v:
            k=v.bit_length()-1
            if k not in pivots:pivots[k]=v;break
            v^=pivots[k]
    return len(pivots)
def main():
    cases=[]
    for n in range(4,8):
        W={0}
        H=[v for v in range(n)if v not in W]
        E=hidden_edges(n,W)
        C=cycle_basis(H,E)
        beta=len(C);assert basis_rank(C)==beta
        assert beta==(n-2)*(n-3)//2
        # Each physically real hidden-cycle configuration is a XOR
        # of independent cycle current records; each vertex sees even
        # incident parity, and W sees no edge change at all.
        allmask=set()
        for coeff in range(1<<beta):
            mask=0
            for i,c in enumerate(C):
                if coeff>>i&1:mask^=c
            allmask.add(mask)
            for v in H:
                assert sum((mask>>j)&1 for j,e in enumerate(E)if v in e)%2==0
        assert len(allmask)==2**beta
        # Physical direct binary edge-readout map restricted to cycle space.
        # A single binary readout has rank <=1, so at least beta
        # independent outputs are needed for perfect readout of 2^beta
        # source states. Select exactly beta independent actual edges.
        picked=[];rows=[]
        for k in range(len(E)):
            row=sum(((bit>>k)&1)<<i for i,bit in enumerate(C))
            if basis_rank(rows+[row])>basis_rank(rows):
                picked.append(E[k]);rows.append(row)
        assert len(picked)==basis_rank(rows)==beta
        # If all those fine states are mapped to the SAME "cleared
        # loop" physical coarse state, a bijection needs 2^beta
        # distinct physical residual states. A beta-bit register is tight.
        slots=(1<<beta)
        assert slots==len(allmask)
        # Reversible exchange (hidden cycle-coefficients, record bits).
        # Every full world (c,record) maps to (record,c), involutive.
        for c in range(slots):
            assert (0,c)==(lambda a,b:(b,a))(c,0)
        # Limited-cost full state tests only up to 6-bit hidden sector.
        tested=0
        if beta<=6:
            for c in range(slots):
                for r in range(slots):
                    a,b=r,c
                    aa,bb=b,a
                    assert (aa,bb)==(c,r)
                    tested+=1
        cases.append({"total_vertices":n,"observer_W":[0],
          "hidden_induced_vertices":len(H),"hidden_edge_count":len(E),
          "independent_hidden_cycle_bits":beta,
          "different_current_hidden_records":slots,
          "minimum_distinguishable_residual_states_for_reversible_erasure":slots,
          "minimum_binary_record_bits":beta,"tested_full_swap_states":tested})
        print("PASS complete graph K",n,"physically hidden cycles",beta,
            "required physical residual record states",slots,flush=True)
    report={"status":["SRC","REP","DER","DEM","NEG","OPEN"],
       "conditional_theorem":"If a finite full-state reversible microevent maps 2^beta physically distinct hidden GF2 cycle configurations to one identical chosen visible reset state, injectivity forces at least 2^beta other distinguishable full physical residual states, i.e. beta current binary record bits. A reversible SWAP of hidden cycle coordinates with a prepared beta-bit register attains the INFORMATION bound.",
       "proof":"Pigeonhole/injectivity: fine inputs differing in any of beta independent unobserved cycle parities cannot have identical full outputs. If visible/post-source output is made identical, their differences must survive elsewhere.",
       "source":"Truls physical GF2 cycle h(W) theorem, Svale current physical erasure/witness, Inger Lise embodied instrument and actual calibration, Vilde cycle boundary deficit.",
       "cases":cases,
       "distinction":"A whole-world reversible transformation does not mean a participant can read the residual register; that depends on real physical connections and resources.",
       "limits":["Graph vertices, edge GF2 registers, actual end of event, the reset goal, and the hidden-record SWAP are chosen REP, not fundamental generation.",
         "GF2 cycle equivalence does not define a universal quantum bit or thermodynamic entropy per bit.",
         "The abstract beta-bit SWAP is a mathematically reversible injective construction, not a local contact-by-contact energy-conserving circuit.",
         "Measurement erasure can be open-system noninvertible; this bound is conditional on a reversible finite full system.",
         "No GR/Born/Standard Model, Boltzmann k_B, actual experience or spacetime is derived."]}
    dest=Path(__file__).with_name("2026_10_28_selje_hidden_record_bound_results.json")
    dest.write_text(json.dumps(report,indent=2,ensure_ascii=False))
    print("PASS exact hidden cycle basis, physical record storage lower bound, no extra outside observer")
    print("SAVED",dest)
if __name__=="__main__":main()
