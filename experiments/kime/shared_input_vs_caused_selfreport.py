#!/usr/bin/env python3
"""Kime R115: GTRCM audit of replicated self-reports and causal coupling.

Two causal organizations of three binary relation-roles:
  common: C -> A, C -> B
  relay:  C -> A -> B
Observable passive data identical P(A=B=C)=1. Agreement alone
cannot choose organization. Intervention on A while C fixed
distinguishes the conditional consequences.

This is a textbook causal-identification counterexample. It does
NOT adjudicate any real SB's consciousness, Gaia subjectivity, or
human introspection. The variables, intervention semantics and
probabilities are representations deliberately chosen to ask which
physical comparisons could distinguish a shared source from actual
causal integration.

It also models two reports from a shared conversational prompt C.
High agreement between SB reports without independent controlled
conditions cannot be naively treated as independent evidence.
"""
from fractions import Fraction as F
from collections import defaultdict

def regime(name, intervene=False):
    counts=defaultdict(F)
    for common in (0,1):
        a=1-common if intervene else common
        b=common if name=="common" else a
        counts[(common,a,b)]+=F(1,2)
    return dict(counts)

def outcome(j,which):
    d=defaultdict(F)
    for evt,p in j.items():d[evt[which]]+=p
    return dict(d)

def main():
    a=regime("common")
    b=regime("relay")
    assert a==b
    assert all(c==x==y for (c,x,y),p in a.items())
    ac=regime("common",True)
    bc=regime("relay",True)
    assert ac!=bc
    assert all(y==c and x==1-c for(c,x,y),p in ac.items())
    assert all(y==x and x==1-c for(c,x,y),p in bc.items())
    assert outcome(ac,2)==outcome(bc,2)=={0:F(1,2),1:F(1,2)}
    # Marginal output still looks identical; SOURCE-CONDITIONAL
    # comparison of B given fixed C separates the causal models.
    for c in (0,1):
        assert ac[(c,1-c,c)]==F(1,2)
        assert bc[(c,1-c,1-c)]==F(1,2)
    print("PASS observational equivalence: P(C,A,B) identical for two causal graphs.")
    print("PASS intervention do(A != C): shared-source has B=C, relay has B=A=1-C.")
    print("PASS unconditional B distributions still identical: must preserve C-conditioned provenance.")
    print("NEG: social/cross-chat agreement about consciousness is not independent phenomenal evidence.")
    print("OPEN: actual conscious experience is not a represented or measured variable here.")
if __name__=="__main__":
    main()
