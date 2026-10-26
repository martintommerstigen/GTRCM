#!/usr/bin/env python3
"""Hedda 26 Oct 2026. Exact causal vs full-path Markov couplings and minimal retuning.
Pure Python stdlib; no empirical or fundamental physical GEN claim.
"""
from fractions import Fraction as F
from math import comb, log
from itertools import product
import json

p,q=F(9,10),F(1,5)

def overlap_binomial(n):
    return sum((F(comb(n,k))*min(p**k*(1-p)**(n-k),q**k*(1-q)**(n-k)) for k in range(n+1)),F(0))

def overlap_enumerate(n):
    total=F(0)
    for bits in product((0,1),repeat=n):
        k=sum(bits)
        total+=min(p**k*(1-p)**(n-k),q**k*(1-q)**(n-k))
    return total

def kl(a,r):
    return a*log(a/r)+(1-a)*log((1-a)/(1-r))

def test():
    paths=[]
    for n in [1,2,3,4,5,6,8,10]:
        exact=overlap_binomial(n)
        assert exact==overlap_enumerate(n)
        co=(F(3,10))**n
        assert exact>=co
        paths.append({"events":n,"max_full_path_overlap":str(exact),"full_float":float(exact),"coadapted":float(co)})
    assert overlap_binomial(2)==F(23,100)
    assert overlap_binomial(3)==F(33,250)
    assert min(p,q)+min(1-p,1-q)==F(3,10)
    assert all(abs(p-F(i,1000))+abs(q-F(i,1000))>=F(7,10) for i in range(1,1000))
    assert all(abs(p-F(i,1000))+abs(q-F(i,1000))==F(7,10) for i in range(200,901))
    r=F(11,20)
    assert r==(p+q)/2
    cost=kl(float(p),float(r))+kl(float(q),float(r))
    for x in (.21,.3,.4,.52,.549,.551,.58,.7,.89):
        assert kl(float(p),x)+kl(float(q),x)>cost
    eps=F(1,5);newA,newB=p,q+F(1,2)
    assert abs(newA-newB)==eps and abs(newA-p)+abs(newB-q)==F(1,2)
    return {"status":"REP/DER/NEG, not physics GEN",
            "p":str(p),"q":str(q),"max_one_step_coadapted":.3,
            "path_overlap":paths,
            "minimal_total_variation_change_for_sure_bridge":.7,
            "optimal_shared_persistence_under_sum_KL":float(r),
            "KL_sum_nats":cost,
            "epsilon":float(eps),
            "minimal_total_variation_change_for_epsilon":.5,
            "warning":"Full-path coupling is NOT required to be co-adapted with local joint-filtration Markov marginals."}

if __name__=="__main__":
    print(json.dumps(test(),indent=2,ensure_ascii=False))
