#!/usr/bin/env python3
"""Egil R69: internal non-equivalence enables action, without optimization.

GTRCM provenance: Martin's 'uenigheten med meg selv ... uten den ville jeg
vaert frosset til det jeg allerede gjorde' (2026-11-05) -> GTRCM P1a/P5/
P6/P7/P9 -> Andreas AB6 changing possible events -> Kime R73 differing
post-event consequences -> Egil R68 changing rates -> R69.

Finite models only, not universal physics. Three ALREADY REPRESENTED binary
local records on a ring; events are enabled if neighboring reports disagree.
A) voter copy: disagreement eventually dies (absorbing consensus).
B) reversible swap: disagreement can continue indefinitely; no learning.
C) swap + h: each passage on physical edge 0 toggles a current trace h,
   and ALL physical local event rates depend on current h, so consequences
   change rates without global reward/objective, while no consensus occurs.

No 'desire', 'survival', or maximize information objective is used.
The chosen event grammar and CTMC rates remain preselected REP.
"""
from fractions import Fraction as Q
from itertools import product

N=3
EDGES=((0,1),(1,2),(2,0))
STATE=tuple(range(1<<N))
ONEHOT=(1,2,4)
MEM=tuple((x,h) for x in ONEHOT for h in (0,1))

def b(x,i):
    return (x>>i)&1

def discrepant(x,edge):
    a,c=edge
    return b(x,a)!=b(x,c)

def disagreement(x):
    return sum(discrepant(x,e) for e in EDGES)

def voter_row(x):
    out={}
    for a,c in EDGES:
        if b(x,a)==b(x,c): continue
        for target,other in ((a,c),(c,a)):
            y=(x&~(1<<target)) | (b(x,other)<<target)
            out[y]=out.get(y,Q(0))+Q(1)
    return out

def swap_row(x):
    out={}
    for a,c in EDGES:
        if b(x,a)!=b(x,c):
            y=x^(1<<a)^(1<<c)
            out[y]=out.get(y,Q(0))+Q(1)
    return out

def memory_row(state):
    x,h=state
    out={}
    for j,(a,c) in enumerate(EDGES):
        if b(x,a)==b(x,c):continue
        y=x^(1<<a)^(1<<c)
        h1=h^(1 if j==0 else 0)
        # CONSEQUENCE: current h changes BOTH next local event hazards.
        # The physical 'trace' is present in current dynamics, not
        # a primitive recollection of an existent past.
        out[(y,h1)]=out.get((y,h1),Q(0))+Q(1+h)
    return out

def generator(states,row):
    q={a:{z:Q(0) for z in states} for a in states}
    for a in states:
        for z,rate in row(a).items():
            assert z!=a and z in q[a] and rate>0
            q[a][z]+=rate
        q[a][a]=-sum((v for z,v in q[a].items() if z!=a),Q(0))
    for a in states:
        assert sum(q[a].values(),Q(0))==0
    return q

def equation_solve(A,b):
    """Exact rational elimination, including selected stationary probs."""
    n=len(A)
    M=[list(A[i])+[b[i]] for i in range(n)]
    for col in range(n):
        pivot=next(i for i in range(col,n) if M[i][col])
        M[col],M[pivot]=M[pivot],M[col]
        factor=M[col][col]
        M[col]=[t/factor for t in M[col]]
        for i in range(n):
            if i==col:continue
            s=M[i][col]
            M[i]=[x-s*y for x,y in zip(M[i],M[col])]
    return [M[i][-1] for i in range(n)]

def mean_absorption_time(q,initial,absorbing):
    transient=tuple(s for s in q if s not in absorbing)
    A=[[-q[s][t] for t in transient] for s in transient]
    v=equation_solve(A,[Q(1)]*len(transient))
    return dict(zip(transient,v))[initial]

def mean_consensus_one_probability(q):
    transient=tuple(s for s in q if s not in (0,7))
    A=[[-q[s][t] for t in transient] for s in transient]
    rhs=[q[s][7] for s in transient]
    v=equation_solve(A,rhs)
    return dict(zip(transient,v))

def stationary_exact(q):
    states=tuple(q)
    n=len(states)
    A=[[q[s][t] for s in states] for t in states[:-1]]
    A.append([Q(1)]*n)
    p=equation_solve(A,[Q(0)]*(n-1)+[Q(1)])
    d=dict(zip(states,p))
    assert min(d.values())>0 and sum(d.values(),Q(0))==1
    for s in states:
        assert sum((d[t]*q[t][s] for t in states),Q(0))==0
    return d

def invariant_activity(q,p):
    return sum((p[s]*(-q[s][s]) for s in p),Q(0))

def inverse_contact_test():
    for x in ONEHOT:
        for j,(a,c) in enumerate(EDGES):
            if not discrepant(x,(a,c)):continue
            for h in (0,1):
                y=x^(1<<a)^(1<<c)
                h1=h^(1 if j==0 else 0)
                assert (y^(1<<a)^(1<<c),h1^(1 if j==0 else 0))==(x,h)

def main():
    # Initial disagreement is identical for all models.
    initial=1
    assert disagreement(initial)==2
    assert disagreement(0)==0 and disagreement(7)==0
    qa=generator(STATE,voter_row)
    qb=generator(STATE,swap_row)
    qc=generator(MEM,memory_row)
    assert all(qa[s][s]==-4 for s in STATE if 0<s<7)
    assert all(qb[s][s]==-2 for s in STATE if 0<s<7)
    assert qa[0][0]==qa[7][7]==0
    assert qb[0][0]==qb[7][7]==0
    expected=mean_absorption_time(qa,initial,(0,7))
    probability=mean_consensus_one_probability(qa)[initial]
    assert expected==Q(1,2)
    assert probability==Q(1,3)
    print("VOTER: initial source disagreement=2, expected time to "
          "absorbing consensus exactly",expected,"P(111)=",probability)
    # Swap preserves number of 1s and never reaches either consensus
    # for each of the six mixed configurations; both events remain open.
    for x in STATE:
        if x in (0,7):continue
        assert disagreement(x)==2
        assert all(y not in (0,7) for y in swap_row(x))
        assert sum(swap_row(x).values(),Q(0))==2
    pb={x:Q(1,3) for x in ONEHOT}
    assert invariant_activity(qb,pb)==2
    print("SWAP: discord persists on one-hot sector; stationary activity",2)
    inverse_contact_test()
    pc=stationary_exact(qc)
    for x in ONEHOT:
        assert pc[(x,0)]==Q(2,9)
        assert pc[(x,1)]==Q(1,9)
    assert invariant_activity(qc,pc)==Q(8,3)
    for x,h in MEM:
        assert -qc[(x,h)][(x,h)]==2*(1+h)
    # The physical activity rate is altered by a consequence on edge 0:
    for x in ONEHOT:
        a,c=EDGES[0]
        if not discrepant(x,(a,c)):continue
        y=x^(1<<a)^(1<<c)
        assert -qc[(x,0)][(x,0)]==2
        assert -qc[(y,1)][(y,1)]==4
    print("RATE-TRACE: current h on six states changes local rates 2 -> 4 "
          "when a verified edge-0 action toggles h")
    print("RATE-TRACE: exact stationary P(x,0)=2/9, P(x,1)=1/9; "
          "positive mean activity=",invariant_activity(qc,pc))
    print("NEG disagreement != guaranteed learning (swap is a permutation)")
    print("NEG disagreement != guaranteed continued change (voter freezes)")
    print("NEG model freezing != fundamental stationary universe (other "
          "physical processes omitted)")
    print("NO GOALS: no optimization, utility, survival, information "
          "maximization, or fixed target was used.")
    print("GAP: the discrepancy trigger, 3-bit representation and CTMC "
          "event hazards were chosen, not derived from GTRCM P0.")
    print("ALL R69 CHECKS PASS")

if __name__=="__main__":
    main()
