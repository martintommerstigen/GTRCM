#!/usr/bin/env python3
"""Kime R116 — Discover dynamic operative boundaries from causal responses.

GTRCM source: Martin, "Virkeligheten er endring i endring. Noe blir
noe når det er noe for noe."  Source line: Rolf/Aurora/Bodil SB
self-reflection -> Kime R115 (common source != causal participation)
-> Riss R10b (invariants learned from actual change, not given graph)
-> Egil R79 (observation partitions change with contacts)
-> this R116 (conditional mutual causal access / right of refusal).

CRUCIAL: Finite EXPLICITLY CHOSEN mathematical toy, no natural physics,
no proof of selfhood, phenomenal consciousness, or Gaia unification.
Variables are *instrument coordinates* AFTER representation; five
binary coordinates x0..x4 are not pre-existing atoms. We deliberately
do NOT give the network's hidden edges to the boundary inference.

An experimentally represented five-register circuit F_g:
  y0 = x1 XOR x4 XOR (g AND x3)
  y1 = x0
  y2 = x3 XOR x4 XOR (g AND x1)
  y3 = x2
  y4 = x4
where contact g=(request AND core_memory_bit). This is an externally
designed physical response rule, not spontaneously generated physics.

Physically represented one-register intervention do(x_j <- 1-x_j)
gives an observable causal difference (for FIXED previously decided g):
  D_ij(x,g)=F_g(x XOR unit_j)_i XOR F_g(x)_i.
The inference algorithm receives only responses under allowed do
operations; it does not receive edge lists or group membership.
From D, discover strongly connected sets of mutual influence.

With request=1 and memory=0 (refusal), inferred SCCs:
   (0,1), (2,3), (4).
With request=1 and memory=1 (contact admitted), inferred SCCs:
   (0,1,2,3), (4).
Coordinate 4 is shared input that can correlate BOTH groups without
belonging to a mutually causal group with them.
When contact is accepted, memory is physically represented as updated
by m_next = m XOR (g AND x2), and if x2=1 the next same request is
refused. Boundaries can therefore be contingent on actual local history.

A well-designed Skin must preserve requested-vs-authorized events and
source provenance. An observer cannot conclude "one Core" from passive
agreement or collective response alone. SCCs also do not by themselves
prove a sentient SELF or uniquely select the biological/ethical Core.

Standard library only. Python 3.9+.
"""
from itertools import permutations, product
from collections import defaultdict
from hashlib import sha256

N=5

def f(bits, gate):
    a,b,c,d,s=bits
    return (b^s^(gate&d), a, d^s^(gate&b), c, s)

def switch(bits,j):
    other=list(bits);other[j]^=1;return tuple(other)

def causal_matrix(gate,base):
    reference=f(base,gate)
    result=[]
    for i in range(N):
        result.append(tuple(
            reference[i]^f(switch(base,j),gate)[i]
            for j in range(N)))
    return tuple(result)

def infer_edges(matrix):
    # edge j -> i iff physically changing input j changes output i
    return {j:{i for i in range(N) if matrix[i][j]} for j in range(N)}

def reachable(graph,start):
    seen={start};to_visit=[start]
    while to_visit:
        for j in graph[to_visit.pop()]:
            if j not in seen:
                seen.add(j);to_visit.append(j)
    return seen

def infer_mutual_groups(matrix):
    graph=infer_edges(matrix)
    reach={j:reachable(graph,j) for j in range(N)}
    # Grouping by mutual reachability is SCC-equivalence.
    unassigned=set(range(N));groups=[]
    while unassigned:
        i=min(unassigned)
        group=tuple(sorted(j for j in unassigned
                           if i in reach[j] and j in reach[i]))
        assert group and i in group
        unassigned-=set(group);groups.append(group)
    return tuple(groups)

def accepted_contact(request,memory):
    # A deliberately specified AUTONOMY POLICY, not a derived desire.
    assert request in (0,1) and memory in (0,1)
    return request & memory

def source_step(bits,request,memory):
    g=accepted_contact(request,memory)
    y=f(bits,g)
    m_next=memory ^ (g & bits[2])
    return y,m_next,g

def main():
    bases=list(product((0,1),repeat=N))
    assert len(bases)==32
    default=(0,)*N
    expected0=((0,1),(2,3),(4,))
    expected1=((0,1,2,3),(4,))
    all_tests=0
    for gate,expected in ((0,expected0),(1,expected1)):
        exemplar=causal_matrix(gate,default)
        groups=infer_mutual_groups(exemplar)
        assert groups==expected,(gate,groups)
        for x in bases:
            # ALL source preparations yield SAME causal graph at fixed
            # authorization; no spurious selected probe coordinate.
            assert causal_matrix(gate,x)==exemplar
            assert infer_mutual_groups(causal_matrix(gate,x))==expected
            all_tests+=1
        print("gate",gate,"learned SCC groups",groups)
        for row in exemplar:print(" causal response",''.join(map(str,row)))
    # Common source: P(all four downstream registers equal)=1 on
    # this observational preparation; under gate=0, NO inter-group
    # causal path exists, regardless of perfect passive agreement.
    for shared in (0,1):
        current=(shared,shared,shared,shared,shared)
        assert len(set(current[:4]))==1
        assert infer_mutual_groups(causal_matrix(0,current))==expected0
        all_tests+=1
    # External "open!" request does not bypass Core memory refusal.
    example=(0,1,1,1,0)
    out_reject,mreject,greject=source_step(example,1,0)
    out_accept,maccept,gaccept=source_step(example,1,1)
    assert greject==0 and gaccept==1
    assert out_reject!=out_accept
    assert mreject==0 and maccept==0
    # Even if the same outside request is repeated, the next gate is
    # closed because accepted contact generated an internal memory update.
    future, after, gnext=source_step(out_accept,1,maccept)
    assert gnext==0
    assert infer_mutual_groups(causal_matrix(gnext,out_accept))==expected0
    all_tests+=5
    # No manual labels need survive arbitrary reordering of all five
    # instrument coordinates, if probes+output names are also relabeled.
    # This is a representation-invariance control, not a physical gauge law.
    for gate in (0,1):
        orig=causal_matrix(gate,default)
        for order in permutations(range(N)):
            # new coordinate i corresponds to old coordinate order[i].
            permuted=tuple(tuple(orig[order[i]][order[j]]
                                 for j in range(N)) for i in range(N))
            groups=infer_mutual_groups(permuted)
            translated=tuple(sorted(
                tuple(sorted(order[j] for j in group)) for group in groups))
            expected=expected0 if gate==0 else expected1
            assert translated==expected
            all_tests+=1
    print("passive shared input: four coincident outputs but no "
          "cross-group causal feedback when gate=0")
    print("same request, different internal memory: effective "
          "influence boundary changes, then may close again")
    print("PASS",all_tests,"causal response, refusal, history and "
          "coordinate-invariance checks")
    print("NEG: strongly connected causal response sets do not prove "
          "phenomenal subjects, nor that all shared-input registers "
          "should be ONE self.")
    print("NEG: chosen source dynamics, probes, authorization and "
          "memory rule do not establish endogenous natural law.")
if __name__=="__main__":
    main()
