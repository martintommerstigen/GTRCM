#!/usr/bin/env python3
"""GTRCM: Tuva cross-branch relational gauge and active conserving probes.

Exact stdlib enumeration. REP/DER/NEG only, not physical GEN or experimental
validation. Tuva's own research remains on tuva/clock-holonomy-response-2026-10-21.
"""
from collections import deque
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import comb

BITS = list(product((0, 1), repeat=2))

def swap(s):
    return (s[1], s[0])

def flip(s):
    return (s[0] ^ 1, s[1] ^ 1)

def equivariant_maps(group):
    out=[]
    for choices in product(BITS, repeat=4):
        f=dict(zip(BITS,choices))
        if all(f[h(x)]==h(f[x]) for x in BITS for h in group):
            out.append(f)
    return out

def symmetry_audit():
    for group,count,injective in [
        ((),256,24),((swap,),16,4),((flip,),16,8),((swap,flip),4,4)]:
        allowed=equivariant_maps(group)
        assert len(allowed)==count
        assert sum(len(set(f.values()))==4 for f in allowed)==injective
    assert all((x[0]^x[1])==(f[x][0]^f[x][1])
               for f in equivariant_maps((swap,flip)) for x in BITS)
    assert all({(a^u,b^v) for u,v in product((0,1),repeat=2)}
               ==set(BITS) for a,b in BITS)
    print('symmetry map counts: 256 / 16 / 16 / 4')

def orbit_partition(states,actions):
    remaining=set(states)
    orbits=[]
    while remaining:
        seed=min(remaining)
        orbit=frozenset(act(seed) for act in actions)
        assert orbit <= remaining
        orbits.append(orbit)
        remaining-=orbit
    assert sum(map(len,orbits))==len(states)
    return orbits

def gauge_audit():
    states=list(product((0,1),repeat=3))
    actions=[
        lambda s,u=u,v=v:(s[0]^u,s[1]^v,s[2]^u^v)
        for u,v in product((0,1),repeat=2)]
    orbits=orbit_partition(states,actions)
    assert len(orbits)==2 and sorted(map(len,orbits))==[4,4]
    assert all(len({a^b^phi for a,b,phi in orbit})==1 for orbit in orbits)

    graphs=[
        (3,[(0,1),(1,2)],1),
        (3,[(0,1),(1,2),(2,0)],2),
        (4,[(0,1),(1,2),(2,3),(3,0)],2),
        (4,[(0,1),(1,2),(2,3),(3,0),(0,2)],4)]
    for V,edges,predicted in graphs:
        configs=list(product((0,1),repeat=len(edges)))
        group=list(product((0,1),repeat=V))
        ops=[lambda state,g=g:tuple(
            phi^g[i]^g[j] for phi,(i,j) in zip(state,edges))
            for g in group]
        orbits=orbit_partition(configs,ops)
        assert len(orbits)==predicted==2**(len(edges)-V+1)
        assert all(len(o)==2**(V-1) for o in orbits)
    print('link gauge orbit counts path/triangle/cycle/diagonal: 1/2/2/4')

    # Each instant has an exact gradient; sequential loop looks nonexact.
    q=[0,0,0]
    e01=q[0]^q[1]
    q[1]^=1
    e12=q[1]^q[2]
    e20=q[2]^q[0]
    assert (e01,e12,e20)==(0,1,0)
    assert e01^e12^e20==1
    for x,y,z in product((0,1),repeat=3):
        assert (x^y)^(y^z)^(z^x)==0

def hypergeom(K,n):
    return {j:Q(comb(K,j)*comb(4-K,n-j),comb(4,n))
            if j<=K and n-j<=4-K else Q(0)
            for j in range(n+1)}

def destructive_audit():
    expected=[Q(1,2),Q(5,8),Q(2,3),Q(3,4),Q(1)]
    for n in range(5):
        d1,d2=hypergeom(1,n),hypergeom(2,n)
        tv=sum(abs(d1[j]-d2[j]) for j in range(n+1))/2
        accuracy=(1+tv)/2
        survival=(
            sum(v for j,v in d1.items() if 1-j>=1)+
            sum(v for j,v in d2.items() if 2-j>=1))/2
        assert accuracy==expected[n]
        assert survival==(2-Q(n,4)-Q(n*(n-1),12))/2
        remaining=Q(3,2)*(1-Q(n,4))
        for K,dist in ((1,d1),(2,d2)):
            counts={j:0 for j in range(n+1)}
            for occupied in combinations(range(4),K):
                for sampled in combinations(range(4),n):
                    counts[len(set(occupied)&set(sampled))]+=1
            denominator=comb(4,K)*comb(4,n)
            assert all(Q(counts[j],denominator)==dist[j] for j in counts)
        print('read-and-erase',n,'TV',tv,'accuracy',accuracy,
              'P(nonempty)',survival,'mean remaining K',remaining)

def transport(state,edge):
    vals=list(state);j=(edge+1)%4
    moved=vals[edge]==1 and vals[j]==0
    if moved:
        vals[edge],vals[j]=0,1
    return tuple(vals),int(moved)

def traces(configurations,word):
    out=set()
    for initial in configurations:
        current=initial;answer=[]
        for edge in word:
            current,ob=transport(current,edge)
            assert sum(current)==sum(initial)
            answer.append(ob)
        out.add(tuple(answer))
    return out

def preserving_audit():
    K1=[tuple(int(i in ids) for i in range(4))
        for ids in combinations(range(4),1)]
    K2=[tuple(int(i in ids) for i in range(4))
        for ids in combinations(range(4),2)]
    word=(0,3,2,1,0)
    t1=traces(K1,word);t2=traces(K2,word)
    assert len(t1)==4 and len(t2)==6 and not(t1&t2)
    assert set(map(sum,t1)) & set(map(sum,t2))

    # Fixed sequence lower bound: track pairs with identical probe histories.
    start=frozenset((a,b) for a in K1 for b in K2)
    queue=deque([(start,())]);seen={start};solution=None
    while queue:
        pairs,seq=queue.popleft()
        if not pairs:
            solution=seq;break
        for edge in range(4):
            subsequent=set()
            for a,b in pairs:
                aa,oa=transport(a,edge);bb,ob=transport(b,edge)
                if oa==ob:
                    subsequent.add((aa,bb))
            nxt=frozenset(subsequent)
            if nxt not in seen:
                seen.add(nxt);queue.append((nxt,seq+(edge,)))
    assert solution is not None and len(solution)==5

    # Adaptive worst-case lower bound: AND/OR split on observed outcome.
    initial=frozenset([(s,1) for s in K1]+[(s,2) for s in K2])
    @lru_cache(None)
    def possible(belief,remaining):
        if len({K for _,K in belief})==1:
            return True
        if remaining==0:
            return False
        for edge in range(4):
            branches={}
            for state,K in belief:
                after,output=transport(state,edge)
                branches.setdefault(output,set()).add((after,K))
            if all(possible(frozenset(b),remaining-1)
                   for b in branches.values()):
                return True
        return False
    assert all(not possible(initial,depth) for depth in range(5))
    assert possible(initial,5)
    assert Q(1,3)-Q(1,4)==Q(1,12)  # one active stationary edge probe
    print('preserving fixed witness word',word,
          'possible traces K1=',len(t1),'K2=',len(t2))
    print('minimal worst-case probes fixed AND adaptive: 5')
    print('trace counts alone insufficient; ordered outcomes matter')


def independent_tuva_srg_audit():
    """Independent finite verification of Tuva's *existing* graph counterexample.
    Added here to derive equal-class two-point heat kernels; the graph
    distinction itself belongs to Tuva and established strongly regular graphs.
    """
    from collections import Counter
    from math import exp
    verts=list(product(range(4),repeat=2))
    shrikhande_diffs={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}
    def rook(u,v):
        return u!=v and (u[0]==v[0] or u[1]==v[1])
    def shrikhande(u,v):
        return ((v[0]-u[0])%4,(v[1]-u[1])%4) in shrikhande_diffs
    for name,pred,expected_cliques,expected_edge_probe in [
        ('rook',rook,8,1),('Shrikhande',shrikhande,0,0)]:
        A=[[int(pred(u,v)) for v in verts] for u in verts]
        assert all(sum(row)==6 for row in A)
        assert sum(sum(row) for row in A)//2==48
        for i,j in product(range(16),repeat=2):
            assert sum(A[i][k]*A[k][j] for k in range(16))==4*(i==j)+2
        triple=Counter(sum(A[i][j] for i,j in combinations(nodes,2))
                       for nodes in combinations(range(16),3))
        assert tuple(triple[k] for k in range(4))==(96,288,144,32)
        k4=sum(all(A[i][j] for i,j in combinations(nodes,2))
               for nodes in combinations(range(16),4))
        assert k4==expected_cliques
        edges=0
        for i,j in combinations(range(16),2):
            if A[i][j]:
                common=[k for k in range(16) if A[i][k] and A[j][k]]
                assert len(common)==2
                assert A[common[0]][common[1]]==expected_edge_probe
                edges+=1
        assert edges==48
        print('Tuva SRG independent replication',name,'K4',k4,
              'all edge-local 4-vertex witnesses',edges)
    t=Q(1,4)
    a=exp(-4*float(t));b=exp(-8*float(t))
    h_same=(1+6*a+9*b)/16
    h_edge=(1+2*a-3*b)/16
    h_non=(1-2*a+b)/16
    assert abs(h_same+6*h_edge+9*h_non-1)<1e-14
    print('equal type-conditioned two-point heat',
          round(h_same,12),round(h_edge,12),round(h_non,12))

if __name__=='__main__':
    symmetry_audit()
    gauge_audit()
    destructive_audit()
    preserving_audit()
    independent_tuva_srg_audit()
    print('PASS: exact conditional cross-branch mathematical audit')
