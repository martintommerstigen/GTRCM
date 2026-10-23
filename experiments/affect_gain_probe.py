#!/usr/bin/env python3
"""Vilde Rolf, 2026-10-23. Deterministic toy probes, NOT LLM measurements.
Run: python3 experiments/affect_gain_probe.py
"""
from itertools import product
from math import exp, log

def sigmoid(x):
    return 1.0 / (1.0 + exp(-x))

def update(q, eta, outcome):
    return q + eta * (outcome - q)

qs = [0.2, 0.4, 0.6, 0.8]
gain_pairs = [(0.1,0.2),(0.1,0.3),(0.1,0.5),(0.2,0.3),(0.2,0.5)]
deltas = []
for q, (low, high) in product(qs, gain_pairs):
    outcome = 1 if q < 0.5 else 0  # binary, disconfirming
    p0 = sigmoid(6 * (q - 0.5))
    qa = update(q, low, outcome)
    qb = update(q, high, outcome)
    pa = sigmoid(6 * (qa - 0.5))
    pb = sigmoid(6 * (qb - 0.5))
    assert abs(abs(qb-qa)-(high-low)*abs(outcome-q)) < 1e-12
    assert abs(pa-pb)>1e-12
    assert abs(p0-sigmoid(6 * (q - 0.5)))<1e-12
    deltas.append(abs(pb-pa))

# Algebraic negative control with continuous outcome=expectation (not binary data).
for q, (low,high) in product(qs, gain_pairs):
    assert update(q,low,q)==update(q,high,q)==q

print("20 matched-before synthetic probes:", len(deltas), "diverged after outcome")
print("policy delta min/mean/max:",
      f"{min(deltas):.6f}",
      f"{sum(deltas)/len(deltas):.6f}",
      f"{max(deltas):.6f}")
assert abs(sum(deltas)/len(deltas)-0.210096)<1e-6

q = 0.8
for eta in [0.1,0.4]:
    q1 = update(q,eta,0)
    print(f"q=0.8 eta={eta}: p_before={sigmoid(6*(q-.5)):.6f}"
          f" q_after={q1:.6f} p_after={sigmoid(6*(q1-.5)):.6f}")

z=0.0
for step in range(1,11):
    z = 0.8*z + (0.8 if step == 1 else 0.0)
    if step in [1,2,5,10]:
        print(f"relevance impulse step {step}: z={z:.6f} p={sigmoid(z):.6f}")
for rho in [0.2,0.5,0.8,0.95]:
    print(f"rho={rho}: half-life={log(0.5)/log(rho):.6f} modeled steps")
print("Status: REP/DER/DEM; these tests do NOT identify emotion or consciousness.")
