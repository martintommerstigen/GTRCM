#!/usr/bin/env python3
"""Egil R78: two GTRCM-compatible nonterminal dynamics, distinct future.

SOURCE: Martin's two core statements + actual infinity + no material
ultimate constituents -> Eik R103/R104 -> Egil R77 -> R78.

This is a precise underdetermination witness: ONT plus coinductive
unboundedness and rate-change do NOT select the actual physical law.
The processes share the same present instrument report and the same
infinite coordinate tree; only one local response coefficient differs.
No world-level physical law is derived, nor is an actual quantum
probability generated. Standard Python only.
"""
from functools import lru_cache

def base_law(address):
    p=(3,5,7)[(len(address)+address.count("1"))%3]
    gain=1+(len(address)%2)
    return p,gain

def calc(root_gain):
    @lru_cache(None)
    def at(address,t):
        if t==0:
            # Same actual initial represented contact record in both laws.
            # Current root x=0, rate=1, common q=0; all others zero.
            return (0,int(address==""),0)
        x,r,q=at(address,t-1)
        xL,rL,qL=at(address+"0",t-1)
        xR,rR,qR=at(address+"1",t-1)
        p,g=base_law(address)
        if address=="":
            g=root_gain
        xnext=(x+g*r+xR)%p
        rnext=(r+1+q)%p
        qnext=q^qL
        return (xnext,rnext,qnext)
    return at

def main():
    # No assumption that the site-index is a primitive physical thing.
    # Both candidate rules exist at every finite address, and all
    # such addresses have children, so neither has a terminal depth.
    a,b=calc(1),calc(2)
    assert a("",0)==b("",0)==(0,1,0)
    assert a("",1)==(1,2,0)
    assert b("",1)==(2,2,0)
    for t in range(2):
        for prefix in ("0","1","00","01","10","11"):
            assert a(prefix,t)==b(prefix,t)
    for prefix in ("","0","1","000","101"):
        p,g=base_law(prefix)
        for q in (0,1):
            for r in range(p):
                assert ((r+1+q)%p)!=r
    # A chosen q-only instrument cannot distinguish at the first
    # contact; a chosen x instrument can. That is "something for
    # something" ONLY relative to a real probe repertoire.
    assert a("",1)[2]==b("",1)[2]
    assert a("",1)[0]!=b("",1)[0]
    print("R78 models A,B both: infinite no-last-depth mathematical tree")
    print("R78 both: nonstatic rate per present event, local consequences")
    print("R78 same current source and current response (0,1,0)")
    print("R78 next physical x-response: A=1, B=2 (model units)")
    print("R78 next q-report: both 0; q-only probe still blind")
    print("UNDERSPECIFICATION: two ontology-compatible models differ.")
    print("NO-GO: the two GTRCM sentences + actual infinity do not "
          "mathematically select Born, gravity or actual cosmic JA.")
    print("ALL R78 CHECKS PASS")

if __name__=="__main__":
    main()
