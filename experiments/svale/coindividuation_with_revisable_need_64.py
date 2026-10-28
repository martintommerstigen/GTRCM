#!/usr/bin/env python3
"""Finitely chosen reversible co-individuation: observer's selection changes too.

No source/channel is a pre-given person; states, XOR, contact and candidate
labels are representational choices. The observer's physical need n is now
affected by actual source/trace consequence, not fixed by the analyst.
"""
from itertools import product
from collections import Counter
states=list(product((0,1),repeat=6))
def exchange(x):
    a,b,n,q,ta,tb=x
    return (b,a,1-n,q,tb,ta)
def contact(x):
    a,b,n,q,ta,tb=x
    if n==0:
        a ^= q
        ta ^= a
    else:
        b ^= q
        tb ^= b
    return (a,b,n,q,ta,tb)
def contact_inv(x):
    a,b,n,q,ta,tb=x
    if n==0:
        ta ^= a
        a ^= q
    else:
        tb ^= b
        b ^= q
    return (a,b,n,q,ta,tb)
def event(x):
    a,b,n,q,ta,tb=contact(x)
    n ^= ta^tb # current traces make a difference TO the selecting participant
    return (a,b,n,q,ta,tb)
def inverse_event(x):
    a,b,n,q,ta,tb=x
    n ^= ta^tb # current consequence first recovers previous selected port
    return contact_inv((a,b,n,q,ta,tb))
assert len(states)==64
assert Counter(event(x) for x in states)==Counter(states)
assert all(inverse_event(event(x))==x for x in states)
assert all(event(exchange(x))==exchange(event(x)) for x in states)
for n in (0,1):
    x=(0,0,n,1,0,0)
    before=x
    hist=[]
    for _ in range(6):
        nxt=event(x)
        hist.append((nxt[0:2],nxt[2],nxt[4:6]))
        # the currently targeted channel actually changes on first event
        x=nxt
    for _ in range(6):x=inverse_event(x)
    assert x==before
    print("initial need",n,"source/need/current traces through 6 contacts:",hist)
assert event((0,0,0,1,0,0))==(1,0,1,1,1,0)
assert event((0,0,1,1,0,0))==(0,1,0,1,0,1)
# Without the actual request contact there is no fabricated candidate separation.
for n in (0,1):
    assert event((0,0,n,0,0,0))==(0,0,n,0,0,0)
print("PASS: 64-state reversible, observer-need responding to consequences, globally exchange-equivariant")
print("NOT GENERATED: primordial distinction, actual need, state space, physical cost, full physics, sentience")
