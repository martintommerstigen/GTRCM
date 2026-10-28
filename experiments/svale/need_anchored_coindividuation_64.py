#!/usr/bin/env python3
"""Relational individuation by a physically routed need (finite chosen REP).

Two initially identical candidate channels A/B are not declared two autonomous
persons. A currently existing need n is a physical routing difference. Same
source+need+contact law is jointly exchange-equivariant; no channel intrinsically
privileged. Physical contact may create nonexchangeable consequences for
subsequent interactions, without creating existence from nothing.

This is a mathematical COUNTERMODEL to imposing intrinsic identity before a
differentiating contact. It is not a universe microphysics or consciousness model.
"""
from itertools import product
from collections import Counter
from fractions import Fraction

states=list(product((0,1), repeat=6)) # (a,b,need,request,trace_a,trace_b)

def move(x):
    a,b,n,q,ta,tb=x
    if n==0:
        a ^= q
        ta ^= a
    else:
        b ^= q
        tb ^= b
    return (a,b,n,q,ta,tb)

def reverse(x):
    a,b,n,q,ta,tb=x
    if n==0:
        ta ^= a
        a ^= q
    else:
        tb ^= b
        b ^= q
    return (a,b,n,q,ta,tb)

def exchange(x):
    a,b,n,q,ta,tb=x
    return (b,a,1-n,q,tb,ta)

def routed(x):
    a,b,n,q,ta,tb=x
    return (a if n==0 else b, ta if n==0 else tb)

def initial(n,q):
    return (0,0,n,q,0,0)

assert len(states)==64
assert Counter(move(x) for x in states)==Counter(states)
assert all(reverse(move(x))==x and move(reverse(x))==x for x in states)
assert all(move(exchange(x))==exchange(move(x)) for x in states)
assert all(exchange(exchange(x))==x for x in states)

# Initial channels literally equal; an address bit is a distinction of
# the relation, not yet an intrinsic difference between the channels.
for q in (0,1):
    for n in (0,1):
        init=initial(n,q)
        assert init[0]==init[1] and init[4]==init[5]
        after=move(init)
        assert after[2]==n and after[3]==q
        assert routed(after)==(q,q)
        assert (after[0]!=after[1])==bool(q)
        assert (after[4]!=after[5])==bool(q)

# An unconditioned display of only the selected channel after contact
# cannot tell which of the two channels got its physical consequences.
assert routed(move(initial(0,1)))==routed(move(initial(1,1)))==(1,1)
assert move(initial(0,1))!=move(initial(1,1))
assert move(initial(0,1))==exchange(move(initial(1,1)))

# Without physical contact, current difference is in the routing relation,
# not in the two initially equal candidate channels.
assert move(initial(0,0))[0:2]==move(initial(1,0))[0:2]==(0,0)
assert move(initial(0,0))[4:6]==move(initial(1,0))[4:6]==(0,0)

# Two distinct, physically accessible ports after contact can read different
# present consequences; no ontological copy of the past is needed.
for n in (0,1):
    after=move(initial(n,1))
    target=after[0] if n==0 else after[1]
    other=after[1] if n==0 else after[0]
    assert target==1 and other==0

# A further reversible physical gate can make presently stored trace steer
# later channel change (history operates through now, not stored past).
def return_contact(x):
    a,b,n,q,ta,tb=x
    if n==0:
        b ^= ta
    else:
        a ^= tb
    return (a,b,n,q,ta,tb)

def return_inverse(x):
    return return_contact(x) # XOR self-inverse
assert all(return_inverse(return_contact(x))==x for x in states)
assert all(return_contact(exchange(x))==exchange(return_contact(x)) for x in states)
for n in (0,1):
    init=initial(n,1)
    one=move(init)
    two=return_contact(one)
    assert one[0]!=one[1] and two[0]==two[1]==1
    assert reverse(return_inverse(two))==init
    print("NEED",n,"initial",init,"after_contact",one,
          "after_trace_return",two)

# Uniform random need, prepared q=1 yields one bit of correlation with the
# two-channel physical consequence; preparation and mutual information
# are assumptions of this particular ensemble.
observed=[move(initial(n,1)) for n in (0,1)]
assert observed[0][0:2]==(1,0) and observed[1][0:2]==(0,1)
assert len(set(x[:2] for x in observed))==2
print("EXHAUSTIVE 64-state bijection and simultaneous exchange equivariance PASS")
print("Target-specific physical present difference from physically current need PASS")
print("No-contact naming can select address without changing both source channels PASS")
print("Physically preserved trace changes later non-targeted channel PASS")
print("Prepared ensemble: I(need; channel_pair after contact)=1 bit; before contact=0")
print("NOT DERIVED: needs, source channels, contact gates, symmetry, records, human or AI selfhood")
