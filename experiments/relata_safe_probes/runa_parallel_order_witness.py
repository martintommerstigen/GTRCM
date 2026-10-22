#!/usr/bin/env python3
"""GTRCM conditional, finite order/provenance witness on Tuva's TASEP ring.

The Runa process is NOT read; the connection to sequence sensitivity is a
question, not an attribution. Python standard library only.
"""
from collections import Counter, defaultdict
from fractions import Fraction as Q
from functools import lru_cache
from itertools import combinations, product
from math import log2

N=4
ORDER_A=(0,1)
ORDER_B=(1,0)
STATES=[tuple(int(i in subset) for i in range(N)) for subset in combinations(range(N),2)]

def transport(state,edge):
    a=list(state);j=(edge+1)%N
    success=int(a[edge] == 1 and a[j] == 0)
    if success:a[edge],a[j]=0,1
    out=tuple(a)
    assert sum(out)==sum(state)
    return out,success

def execute(state,edges):
    bits=[]
    for edge in edges:
        state,success=transport(state,edge)
        bits.append(success)
    return tuple(bits),state

def histograms(extension=(),mode='trace'):
    results=[]
    for prior in (ORDER_A,ORDER_B):
        counter=Counter()
        for state in STATES:
            bits,final=execute(state,prior+tuple(extension))
            if mode=='trace':observation=bits
            elif mode=='final':observation=final
            elif mode=='both':observation=(bits,final)
            elif mode=='site1_trace':observation=(bits,final[1])
            elif mode=='count':observation=sum(bits)
            else:raise ValueError(mode)
            counter[observation]+=1
        results.append(counter)
    return results

def total_variation(a,b):
    return sum((abs(a[k]-b[k]) for k in a.keys()|b.keys()),0)*Q(1,2*len(STATES))

def bayes_accuracy(a,b):
    return (1+total_variation(a,b))/2

def mutual_info_bits(a,b):
    score=0.
    for key in a.keys()|b.keys():
        total=a[key]+b[key]
        for c in (a[key],b[key]):
            if c:
                score+=(c/(2*len(STATES)))*log2(2*c/total)
    return score

def best_fixed(n):
    results=[]
    for extra in product(range(N),repeat=n):
        d=histograms(extra)
        results.append((total_variation(*d),extra))
    tv=max(t for t,_ in results)
    return tv,[word for t,word in results if t==tv]

def adaptive_one_probe():
    # Policy for each old reaction prefix chooses one extra physical edge.
    prefixes=tuple(product((0,1),repeat=2))
    best=Q(-1);policies=[]
    for choices in product(range(N),repeat=4):
        mapping=dict(zip(prefixes,choices))
        counts=[Counter(),Counter()]
        for order_index,order in enumerate((ORDER_A,ORDER_B)):
            for state in STATES:
                prefix,now=execute(state,order)
                edge=mapping[prefix]
                _,out=transport(now,edge)
                counts[order_index][prefix+(out,)]+=1
        score=total_variation(*counts)
        if score>best:best=score;policies=[mapping]
        elif score==best:policies.append(mapping)
    return best,policies

def initial_beliefs():
    by_prefix=defaultdict(list)
    for h,word in enumerate((ORDER_A,ORDER_B)):
        for state in STATES:
            prefix,now=execute(state,word)
            by_prefix[prefix].append((h,now))
    return by_prefix

@lru_cache(None)
def adaptive_best_correct_count(belief,remaining):
    # Unnormalised correctly classified count over initial equally likely worlds.
    baseline=max(sum(h==0 for h,_ in belief),sum(h==1 for h,_ in belief))
    if not remaining:return baseline
    optimum=baseline
    for edge in range(N):
        branches=([],[])
        for h,state in belief:
            new,out=transport(state,edge)
            branches[out].append((h,new))
        value=sum(adaptive_best_correct_count(tuple(sorted(child)),remaining-1)
                  for child in branches if child)
        optimum=max(optimum,value)
    return optimum

def audit():
    assert len(STATES)==6
    tA,tB=histograms()
    assert tA==tB==Counter({(0,0):2,(0,1):2,(1,0):1,(1,1):1})
    assert total_variation(*histograms(mode='count'))==0
    assert total_variation(*histograms(mode='final'))==Q(1,3)
    assert total_variation(*histograms(mode='both'))==Q(2,3)
    assert total_variation(*histograms(mode='site1_trace'))==Q(2,3)
    assert abs(mutual_info_bits(*histograms(mode='trace')))<1e-14
    assert abs(mutual_info_bits(*histograms(mode='both'))-Q(2,3))<1e-14
    assert best_fixed(0)[0]==0
    assert best_fixed(1)==(Q(1,3),[(2,),(3,)])
    tv2,words2=best_fixed(2)
    assert tv2==Q(2,3) and (2,1) in words2 and (3,0) in words2
    one_adaptive, policies=adaptive_one_probe()
    assert one_adaptive==Q(1,2)

    # Identical old transcript + identical complete current state
    # under different historical words makes every future local probe blind.
    a,b=histograms(mode='both')
    collisions={key:(a[key],b[key]) for key in a.keys()&b.keys()}
    assert collisions=={
        ((0,0),(0,1,1,0)):(1,1),
        ((0,0),(0,0,1,1)):(1,1)
    }
    # Only two combined observations are historically ambiguous:
    # each has one world under A and one under B (four of twelve).
    marginal=Counter()
    for (history,now),source_counts in collisions.items():
        assert source_counts==(1,1)
        marginal[(history,now)]+=sum(source_counts)
    assert sum(marginal.values())==4
    assert Q(sum(marginal.values()),12)==Q(1,3)
    # With an origin label supplied ONLY for these two cases,
    # every joint (trace,state,optional-label) outcome identifies A/B.
    labelled=Counter()
    for hypothesis,word in enumerate((ORDER_A,ORDER_B)):
        for start in STATES:
            old,final=execute(start,word)
            key=(old,final)
            label=hypothesis if key in collisions else None
            labelled[(old,final,label,hypothesis)]+=1
    summary=Counter()
    for (old,final,label,hypothesis),count in labelled.items():
        summary[(old,final,label)]+=count
    assert max(summary.values())==1
    by_prefix=initial_beliefs()
    for n in range(7):
        max_correct=sum(adaptive_best_correct_count(tuple(sorted(belief)),n)
                        for belief in by_prefix.values())
        assert max_correct==([6,9,10,10,10,10,10][n])
    assert bayes_accuracy(*histograms(mode='both'))==Q(5,6)

    # Noncommutation of adjacent pair transport on 3-site substrings.
    for s in product((0,1),repeat=3):
        ext=s+(0,)
        ab=execute(ext,(0,1))[1][:3]
        ba=execute(ext,(1,0))[1][:3]
        assert (ab!=ba)==(s in ((1,0,0),(1,1,0)))

    print('K=2 start states:',len(STATES))
    print('two-step reaction histogram:',tA)
    print('TV trace/count/final/joint:',0,0,Q(1,3),Q(2,3))
    print('I order: trace',0,'joint',mutual_info_bits(*histograms(mode='both')))
    print('one fixed probe: TV',best_fixed(1)[0],'accuracy',Q(2,3))
    print('one adaptive probe: TV',one_adaptive,'accuracy',Q(3,4),
          'winning policies',len(policies))
    print('two fixed probes: TV',tv2,'accuracy',Q(5,6),
          'winning extra words',words2)
    print('indistinguishable collisions:',collisions)
    print('best adaptive accuracy, 0..6 extra:',
          [Q(k,12) for k in [6,9,10,10,10,10,10]])
    print('PASS: finite exact model; Runa work not observed; no physical GEN')

if __name__=='__main__':
    audit()
