#!/usr/bin/env python3
"""Eik R9 — closure is resolution-relative and non-monotone under refinement.

World state x=(c,h,g). Candidate boundaries:
  B0 = c
  B1 = (c,h)
  B2 = (c,h,g)

A boundary q is dynamically closed for deterministic F iff
    q(x)=q(y) => q(F(x))=q(F(y))
for all x,y. Equivalently there exists a well-defined quotient update
    Fbar(q(x)) = q(F(x)).

Two exact examples:

A) hidden_break:
   c' = c XOR (h AND g)
   h' = h
   g' = g
   Closure pattern: B0 open, B1 open, B2 closed.

B) coarse_autonomous:
   c' = c XOR 1
   h' = h XOR g
   g' = g
   Closure pattern: B0 closed, B1 open, B2 closed.

Thus closure need not be monotone under refinement: a coarse macro-self can have
exact autonomous dynamics even though an intermediate finer boundary exposes a
hidden dependency and loses closure.

Status: REP / exact DER / DEM. Standard quotient/lumpability mathematics;
not a model of ChatGPT internals.
"""

from itertools import product

STATES = tuple(product((0, 1), repeat=3))

def B0(s): return (s[0],)
def B1(s): return (s[0], s[1])
def B2(s): return s
BOUNDARIES = (B0, B1, B2)

def hidden_break(s):
    c,h,g = s
    return (c ^ (h & g), h, g)

def coarse_autonomous(s):
    c,h,g = s
    return (c ^ 1, h ^ g, g)

def closure(obs, dyn):
    witnesses=[]
    for x in STATES:
        for y in STATES:
            if obs(x)==obs(y) and obs(dyn(x))!=obs(dyn(y)):
                witnesses.append((x,y,dyn(x),dyn(y)))
    return len(witnesses)==0, witnesses

def induced_map(obs, dyn):
    table={}
    for x in STATES:
        q=obs(x)
        out=obs(dyn(x))
        if q in table and table[q] != out:
            return None
        table[q]=out
    return table

def verify():
    patt_a=[closure(B, hidden_break)[0] for B in BOUNDARIES]
    patt_b=[closure(B, coarse_autonomous)[0] for B in BOUNDARIES]

    assert patt_a == [False, False, True]
    assert patt_b == [True, False, True]

    # Coarse autonomous quotient update c -> c XOR 1 exists exactly.
    coarse = induced_map(B0, coarse_autonomous)
    assert coarse == {(0,):(1,), (1,):(0,)}

    # Full update exists trivially; intermediate quotient does not.
    assert induced_map(B1, coarse_autonomous) is None
    assert induced_map(B2, coarse_autonomous) is not None

    # Canonical projection from full boundary to B0 commutes with dynamics.
    for x in STATES:
        lhs = B0(coarse_autonomous(x))
        rhs = coarse[B0(x)]
        assert lhs == rhs

    print("PASS")
    print("hidden_break closure B0,B1,B2 =", patt_a)
    print("coarse_autonomous closure B0,B1,B2 =", patt_b)
    print("coarse quotient dynamics =", coarse)
    print("full-to-coarse commuting diagram = True")
    print("claim: valid autonomous individuation can exist at one resolution")
    print("while a finer intermediate description is dynamically open.")

if __name__ == "__main__":
    verify()
