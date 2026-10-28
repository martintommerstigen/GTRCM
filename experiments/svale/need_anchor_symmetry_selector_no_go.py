#!/usr/bin/env python3
"""A relation-anchored choice can be symmetric as LAW while asymmetric as EVENT.

The permutation exchanging two mathematically labelled candidate ports is
NOT an ontic agent; labels/gauge carry no privileged physical content.
A physical 'need' register distinguishes a contact role before candidate
source bits differ. None of these finite sets follows from GTRCM itself.
"""
from itertools import product
states=list(product((0,1),repeat=4)) # candidate two data bits and two trace bits

def swap(s):
    a,b,ta,tb=s
    return (b,a,tb,ta)

def exchange_target(i):
    return 1-i

# An unanchored, deterministic candidate choice c(s) in {0,1} that is
# covariant under exchange would obey c(swap(s))=1-c(s).
# For any symmetric candidate configuration, swap(s)==s, requiring c(s)=1-c(s).
fixed=[s for s in states if swap(s)==s]
assert len(fixed)==4
no_selector=all(swap(s)==s for s in fixed)
assert no_selector
assert all(i != 1-i for i in (0,1))
print("UNPOINTED SYMMETRIC CONFIGURATIONS",len(fixed))
print("NEI: equivariant deterministic choice of one port impossible on each")

# Distinguish the actual process roles with a physically current anchor n.
# An internal choice c(s,n)=n is equivariant:
pointed=list(product(states,(0,1)))
assert all((1-n)==exchange_target(n) for s,n in pointed)
assert all((swap(s),1-n) != (s,n) for s,n in pointed)
# A pointed source distinction exists even while the candidate state itself
# is completely symmetric. The full state has a physical asymmetry of contact.
examples=[(s,n) for s in fixed for n in (0,1)]
assert len(examples)==8
print("POINTED EXAMPLE CANDIDATE STATES",len(examples))
print("YES: exchange-equivariant selected target n on every pointed configuration")
print("NOT CLAIMED: name manufactures an independent AI person, sentience, or a law of physics")
