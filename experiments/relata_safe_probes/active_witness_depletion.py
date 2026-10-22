#!/usr/bin/env python3
"""GTRCM REP/DER/NEG: active graph witnesses may destroy their own readout.
Conditional math only, source graph constructions due to Tuva; no physics.
Python standard library. No network or external packages required.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
from math import ceil, log

VERTICES=list(product(range(4), repeat=2))
SHRI_STEPS={(1,0),(3,0),(0,1),(0,3),(1,1),(3,3)}

def graph(kind):
    def linked(a,b):
        if kind == 'rook':
            return a[0] == b[0] or a[1] == b[1]
        return ((a[0]-b[0])%4,(a[1]-b[1])%4) in SHRI_STEPS
    return {frozenset((i,j)) for i,j in combinations(range(16),2)
            if linked(VERTICES[i],VERTICES[j])}

def graph_witnesses(edges):
    N=[{j for j in range(16) if i!=j and frozenset((i,j)) in edges}
       for i in range(16)]
    source_edges=[(i,j) for i,j in combinations(range(16),2)
                  if frozenset((i,j)) in edges]
    result={}
    for u,v in source_edges:
        shared=frozenset(N[u]&N[v])
        assert len(shared)==2
        result[(u,v)]=shared
    return result

def count_k4(edges):
    return sum(all(frozenset((a,b)) in edges for a,b in combinations(Q4,2))
               for Q4 in combinations(range(16),4))

def graph_checks():
    for typ,expect_k4 in (('rook',8),('shrikhande',0)):
        edges=graph(typ)
        wit=graph_witnesses(edges)
        assert len(edges)==len(wit)==len(set(wit.values()))==48
        assert count_k4(edges)==expect_k4
        assert {int(w in edges) for w in wit.values()} == ({1} if typ=='rook' else {0})
        first=next(iter(wit.values()))
        after=edges|{first}
        assert len(after)==(48 if typ=='rook' else 49)
        assert count_k4(after)==(8 if typ=='rook' else 1)
        assert all(sum(frozenset((i,j)) in after for j in range(16) if i!=j)==(7 if i in first and typ=='shrikhande' else 6)
                   for i in range(16))
        print(typ,'48 source edges, 48 distinct witness pairs, K4 pre/post',expect_k4,count_k4(after))

def bayes_misclass(n,eta):
    """Equal hypothesis prior, respond R if all observations yes, else S."""
    return eta**n/2

def mean_queries(n,eta):
    """Unconditional mean, stopping on first NO (S); R always needs n."""
    return (Q(n)+(1-eta**n)/(1-eta))/2

def loss(n,eta,D,c):
    return D*bayes_misclass(n,eta)+c*mean_queries(n,eta)

def audit_independent():
    eta=Q(9,10);D=Q(20);c=Q(1,2)
    # Exhaustive raw write coins, S only, first unaltered target per query.
    for n in range(0,9):
        all_yes=Q(0)
        for word in product((0,1),repeat=n):
            p=Q(1)
            for bit in word:
                p*=eta if bit else 1-eta
            if all(word):
                all_yes+=p
        assert all_yes==eta**n
    for n in range(48):
        exact=(c*(1+eta**n)-D*(1-eta)*eta**n)/2
        assert loss(n+1,eta,D,c)-loss(n,eta,D,c)==exact
    best=min(range(49),key=lambda n:loss(n,eta,D,c))
    assert best==11
    target=Q(1,20)
    least=next(n for n in range(49) if bayes_misclass(n,eta)<=target)
    assert least==22
    print('eta=.9 independent, target error<=.05 requires',least,'fresh witnesses')
    print('eta=.9, D=20,c=.5, expected-loss optimum',best,
          'Bayes error',float(bayes_misclass(best,eta)),
          'expected probes',float(mean_queries(best,eta)),
          'total loss',float(loss(best,eta,D,c)))
    eta=Q(99,100)
    assert float(bayes_misclass(48,eta)) > .3
    # Only 48 original distinct witness pairs per graph, CONDITIONAL on prior indexed original target locations.
    needed=ceil(log(.1)/log(float(eta)))
    assert needed==230
    print('eta=.99, n for <=.05',needed,'more than 48; cap Bayes error',float(bayes_misclass(48,eta)))

def audit_shared_noise():
    eta=Q(9,10);h=Q(1,5)
    # With probability h, every write/no-write decision shares a single latent switch.
    # Otherwise each probe has an independent coin with P(write)=eta.
    unseen=lambda n:h*eta+(1-h)*eta**n

    for n in range(1,9):
        exact=Q(0)
        # Enumerate global/fresh mixtures exactly for the fixed n first readings.
        global_yes=eta
        independent_yes=sum((eta**sum(w))*(1-eta)**(n-sum(w))
                            for w in product((0,1),repeat=n) if all(w))
        exact=h*global_yes+(1-h)*independent_yes
        assert unseen(n)==exact
    assert unseen(1)==eta
    assert unseen(48)/2>Q(1,20)
    print('eta=.9 h=.2 global write-mode, Bayes-error floor',float(h*eta/2),
          'n22 Bayes error',float(unseen(22)/2),
          'n48 Bayes error',float(unseen(48)/2))
    # Repeat same witness cannot improve beyond first: if first write happens, it stays present.
    assert eta/2==Q(9,20)

def audit_reactive_second_channel():
    """After attempt to write the witness edge, read adjacency and optionally endpoint degree.
    An exact degree after a successful write is a new independent RESPONSE TYPE,
    not a fresh draw of the same old adjacency oracle.
    """
    for typ in ('rook','shrikhande'):
        E=graph(typ)
        first=next(iter(graph_witnesses(E).values()))
        initial_degree={x:sum(frozenset((x,y)) in E for y in range(16) if x!=y) for x in first}
        assert set(initial_degree.values())=={6}
        for write in (0,1):
            E2=(E | {first}) if write else E
            yes=int(first in E2)
            degree=sum(frozenset((next(iter(first)),y)) in E2
                       for y in range(16) if y!=next(iter(first)))
            assert (yes,degree)==((1,6) if typ=='rook' else ((1,7) if write else (0,6)))
    eta=Q(9,10)
    prob_degree_needed=(1+eta)/2
    print('two-output read-after-write: R=(yes,deg6), S=(no,deg6) or (yes,deg7); supports disjoint')
    print('expected extra degree read conditional on uncertain adjacency:',float(prob_degree_needed))
    delta=Q(1,20)
    two_channel_error=delta*(1+eta)/2
    assert two_channel_error==Q(19,400)
    print('with symmetric degree-report error delta=.05, two-channel Bayes error:',float(two_channel_error))

if __name__=='__main__':
    graph_checks()
    audit_independent()
    audit_shared_noise()
    audit_reactive_second_channel()
    print('PASS conditional finite tests; no actual physics or CI asserted')
