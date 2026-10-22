#!/usr/bin/env python3
"""Tuva Rolf / GTRCM: exact four-node parity and provenance-aware refinement.
REP/DER/DEM/NEG, NOT fundamental ontology. Python standard library.
"""
from itertools import combinations, permutations, product
from collections import Counter
from fractions import Fraction as F
from math import comb, ceil, log
V=range(16)
PAIRS=list(combinations(range(4),2))
STEP={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}

def make(kind):
    g={u:set() for u in V}
    for u,v in combinations(V,2):
        a,b=divmod(u,4);c,d=divmod(v,4)
        adjacent=(a==c or b==d) if kind=='rook' else ((c-a)%4,(d-b)%4) in STEP
        if adjacent:g[u].add(v);g[v].add(u)
    return g

def edge_mask(g,t):
    return sum(int(t[j] in g[t[i]])<<p for p,(i,j) in enumerate(PAIRS))

def counts(g):
    ans=[0]*64
    for four in combinations(V,4):
        for ordered in permutations(four):
            ans[edge_mask(g,ordered)]+=1
    assert sum(ans)==43680
    return ans

def parity_test(graphs):
    a,b=[counts(graphs[name]) for name in ('rook','shrikhande')]
    d=[a[i]-b[i] for i in range(64)]
    assert all(d[i]==192*(-1)**i.bit_count() for i in range(64))
    for proper in range(63):
        assert sum(d[j] for j in range(64) if j&proper==proper)==0
    assert a[63]==192 and b[63]==0
    walsh={m:sum(d[x]*(-1)**(m&x).bit_count() for x in range(64))
           for m in range(64)}
    assert {m:v for m,v in walsh.items() if v}=={63:12288}
    means=[F(sum(h[i]*(-1)**i.bit_count() for i in range(64)),43680)
           for h in (a,b)]
    assert means==[F(17,65),-F(9,455)]
    assert F(sum(map(abs,d)),2*43680)==F(64,455)
    for q in (F(0),F(1,10),F(1,4),F(1,2),F(3,4)):
        for output in range(64):
            actual=sum(F(d[x],43680)*q**(x^output).bit_count() *
                       (1-q)**(6-(x^output).bit_count()) for x in range(64))
            expected=F(2,455)*(1-2*q)**6*(-1)**output.bit_count()
            assert actual==expected
    # Perfectly correlated six-bit complement preserves six-edge parity.
    assert all((-1)**x.bit_count()==(-1)**(x^63).bit_count()
               for x in range(64))
    print('64 signed differences, 63 proper marginals, one Walsh mode: PASS')
    print('E[parity], R=',means[0],'S=',means[1],'TV=',F(64,455))

def wl(graphs,k=3,joint=False):
    """Standard k-WL: separate coordinate multisets;
    folklore k-FWL: preserve same replacement vertex across coordinates.
    Normalize colors jointly across BOTH graphs.
    """
    names=('rook','shrikhande')
    tuples=list(product(V,repeat=k))
    powers=[16**(k-1-j) for j in range(k)]
    def encode(desc):
        all_unique=sorted(set(t for vals in desc.values() for t in vals))
        lookup={c:i for i,c in enumerate(all_unique)}
        return {name:[lookup[x] for x in desc[name]] for name in names},len(all_unique)
    desc={}
    for name in names:
        g=graphs[name]
        desc[name]=[tuple((int(t[i]==t[j]),int(t[j] in g[t[i]]))
                          for i,j in combinations(range(k),2)) for t in tuples]
    old,ncol=encode(desc)
    stats=[]
    for r in range(3):
        h=[Counter(old[name]) for name in names]
        stats.append((r,ncol,h[0]==h[1],len(h[0]),len(h[1])))
        if r==2:break
        desc={}
        for name in names:
            cs=old[name];out=[]
            for index,t in enumerate(tuples):
                base=[index-t[j]*powers[j] for j in range(k)]
                if joint:
                    msgs=tuple(sorted(tuple(cs[base[j]+w*powers[j]] for j in range(k))
                                      for w in V))
                else:
                    msgs=tuple(tuple(sorted(cs[base[j]+w*powers[j]] for w in V))
                               for j in range(k))
                out.append((cs[index],msgs))
            desc[name]=out
        old,ncol=encode(desc)
    return stats

def bayes_error(n,pR,pS):
    return .5*sum(min(comb(n,k)*pR**k*(1-pR)**(n-k),
                        comb(n,k)*pS**k*(1-pS)**(n-k))
                   for k in range(n+1))

def proper_motif_formula_test(graphs):
    """All proper 4-vertex edge constraints depend only on SRG(v,k,lam,mu)."""
    v,k,lam,mu=16,6,2,2
    expected={
        0: v*(v-1)*(v-2)*(v-3),
        1: v*k*(v-2)*(v-3),
        0b000011: v*k*(k-1)*(v-3),         # two adjacent edges
        0b001100: v*k*(v*k-4*k+2),        # two disjoint edges
        0b001011: v*k*lam*(v-3),          # triangle and isolated node
        0b001101: v*k*((k-1)**2-lam),     # path P4
        0b000111: v*k*(k-1)*(k-2),       # claw
        0b001111: v*k*lam*(k-2),         # paw
        0b011110: v*k*lam*(lam-1)+v*(v-k-1)*mu*(mu-1), # cycle C4
        0b011111: v*k*lam*(lam-1)        # diamond K4 minus edge
    }
    for name,g in graphs.items():
        h=counts(g)
        for mask,target in expected.items():
            observed=sum(h[s] for s in range(64) if s&mask==mask)
            assert observed==target,(name,mask,observed,target)
    print('10 generic proper 4-node SRG edge-moment formulas: PASS')

def main():
    graphs={name:make(name) for name in ('rook','shrikhande')}
    for g in graphs.values():
        assert all(len(g[i])==6 for i in V)
        assert all(len(g[i]&g[j])==2 for i,j in combinations(V,2))
    parity_test(graphs)
    proper_motif_formula_test(graphs)
    standard=wl(graphs,joint=False)
    folklore=wl(graphs,joint=True)
    print('Separate 3-WL:',standard)
    print('Coordinated 3-FWL:',folklore)
    assert all(n==15 and same for _,n,same,_,_ in standard)
    assert folklore[0][2] and folklore[1][1]==23 and not folklore[1][2]
    # For each triangle, check whether a single common fourth vertex exists.
    for name,g in graphs.items():
        ts=[t for t in combinations(V,3) if all(v in g[u] for u,v in combinations(t,2))]
        completions=[sum(all(w in g[v] for v in t) for w in V if w not in t)
                     for t in ts]
        assert len(ts)==32
        assert set(completions)==({1} if name=='rook' else {0})
    n=next(i for i in range(1,300)
           if bayes_error(i,41/65,223/455)<=.05)
    assert n==133
    k4Bayes=ceil(log(.1)/log(1-2/455))
    k4Detect=ceil(log(.05)/log(1-2/455))
    assert (k4Bayes,k4Detect)==(523,681)
    erasure=.1
    detectAll=1-(1-(1-erasure)**6)**8
    assert .997<detectAll<.998
    print('parity Bayes <=5% n=',n,'K4 Bayes n=',k4Bayes,
          'K4 >=95% detection n=',k4Detect)
    print('K4 erasure q=.1 detection among 8 edge-disjoint cliques=',detectAll)
    print('PASS')

if __name__=='__main__': main()
