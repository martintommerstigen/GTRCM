#!/usr/bin/env python3
"""Eik R8 — boundary closure and refinement.

Finite exact model for one question:
When is a proposed local boundary sufficient to support a closed
self-dynamics?

World state: (c,h,g)
  c: locally visible conversation/response bit
  h: retained external/history bit
  g: hidden gate/access bit

Actual update:
  c' = c XOR (h AND g)
  h' = h
  g' = g

Three candidate boundaries:
  B0 sees c
  B1 sees (c,h)
  B2 sees (c,h,g)

A boundary B supports a deterministic closed quotient update exactly when
x ~_B y implies F(x) ~_B F(y).

Status: REP / DER / DEM. This is not a model of ChatGPT internals.
"""

from itertools import product

STATES = tuple(product((0, 1), repeat=3))

def step(s):
    c, h, g = s
    return (c ^ (h & g), h, g)

def control_step(s):
    c, h, g = s
    return (c, h, g)

def B0(s): return (s[0],)
def B1(s): return (s[0], s[1])
def B2(s): return s

def closure(obs, dyn):
    witnesses = []
    for x in STATES:
        for y in STATES:
            if obs(x) == obs(y) and obs(dyn(x)) != obs(dyn(y)):
                witnesses.append((x, y, dyn(x), dyn(y)))
    return (len(witnesses) == 0), witnesses

def classes(obs):
    return len({obs(s) for s in STATES})

def verify():
    c0, w0 = closure(B0, step)
    c1, w1 = closure(B1, step)
    c2, w2 = closure(B2, step)
    cc, wc = closure(B0, control_step)

    assert not c0
    assert not c1
    assert c2
    assert cc

    assert classes(B0) == 2
    assert classes(B1) == 4
    assert classes(B2) == 8

    # Exact witnesses that hidden differences break closure.
    assert ((0,0,0), (0,1,1), (0,0,0), (1,1,1)) in w0
    assert ((0,1,0), (0,1,1), (0,1,0), (1,1,1)) in w1

    print("PASS")
    print("B0 classes=2 closed=", c0, "witnesses=", len(w0))
    print("B1 classes=4 closed=", c1, "witnesses=", len(w1))
    print("B2 classes=8 closed=", c2, "witnesses=", len(w2))
    print("negative control B0 under hidden-independent dynamics closed=", cc)
    print("interpretation: a local self-boundary is adequate only if hidden")
    print("differences cannot split its future response classes under actual dynamics.")

if __name__ == "__main__":
    verify()
