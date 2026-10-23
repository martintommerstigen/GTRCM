#!/usr/bin/env python3
"""Vilde Rolf, 2026-10-23.
Twenty matched synthetic attribution models and a stronger mediator
counterexample. NOT introspection, human data, or experiments on GPT-6.
"""
from math import exp
from itertools import product

def logistic(z):
    return 1.0 / (1.0 + exp(-z))

# D: correction/directive present, H: relevant history present.
# The Vilde conversation has both, confounding their behavioral effects.
models = [(2*i/19, 2-2*i/19) for i in range(20)]
observed, d_only, h_only = [], [], []
for bd,bh in models:
    p=logistic(bd+bh)
    observed.append(p)
    d_only.append(logistic(bd))
    h_only.append(logistic(bh))
    assert abs(p-logistic(2))<1e-14

p=observed[0]
fisher=p*(1-p)
assert len(models)==20
assert abs(2*fisher-0.209987170807013)<1e-9

# Ideal factorial variation in D,H identifies two logistic coefficients
# under the correctly specified additive model, including an intercept.
design=[(1,d,h) for d,h in product((0,1),repeat=2)]
def determinant3(m):
    a,b,c=m
    return a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0])
assert abs(determinant3(design[:3]))==1

print(f"20/20 modeled explanations: p(D=1,H=1)={p:.9f}")
print(f"D only predictions span {min(d_only):.9f} to {max(d_only):.9f}")
print(f"H only predictions span {min(h_only):.9f} to {max(h_only):.9f}")
print(f"Observed Fisher eigenvalues: {2*fisher:.9f}, 0")
print(f"Factorial rank-3 witness minor: {determinant3(design[:3])}")

# Stronger: even all D,H combinations do not distinguish two causal
# descriptions, one where H directly affects output and another
# where an unmeasured intermediary F=H mediates its effect.
for d,h in product((0,1),repeat=2):
    direct=logistic(d+h)
    f=h
    mediated=logistic(d+f)
    assert direct==mediated
    print(f"D={d} H={h}: direct={direct:.9f}, mediator={mediated:.9f}")
print("A latent intermediary is NOT thereby a felt emotion.")
print("No claim of weight changes, affective experience or LLM measurement.")
