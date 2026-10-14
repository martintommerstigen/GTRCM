#!/usr/bin/env python3
"""Reproduce all 60 JSON snapshot observables from Vera's 2026-10-14 urn code.
This reconstructs derived metrics with the same RNG and update procedure.
Assumed model, not physical GEN. Requirements: Python 3, NumPy.
Run from anywhere: python notes/verify_history_amplification_2026_10_14.py
"""
import json
from pathlib import Path
import numpy as np

raw = Path(__file__).with_name("source_snapshots") / "gtrcm_history_amplification_results_2026_10_14.json"
reference = json.loads(raw.read_text(encoding="utf-8"))
verified = 0
for alpha in (.5, 1.0, 1.5, 2.0):
    rng = np.random.default_rng(64002026 + round(alpha * 1000))
    counts = np.zeros((4000, 3), dtype=int)
    first = None
    uninterrupted = np.ones(4000, dtype=bool)
    for t in range(1, 3001):
        weights = (counts + 1).astype(float) ** alpha
        cumulative = np.cumsum(weights, axis=1)
        draw = rng.random(4000) * cumulative[:, -1]
        choice = (draw >= cumulative[:, 0]).astype(int) + (draw >= cumulative[:, 1]).astype(int)
        if first is None:
            first = choice.copy()
        uninterrupted &= choice == first
        counts[np.arange(4000), choice] += 1
        if t not in (100, 1000, 3000):
            continue
        share = counts / t
        H = np.sum(share * share, axis=1)
        computed = {
            "mean_concentration": float(H.mean()),
            "sd_concentration": float(H.std()),
            "fraction_dominance_0.8": float(np.mean(np.max(share, axis=1) >= .8)),
            "fraction_first_uninterrupted": float(np.mean(uninterrupted)),
            "mean_share_by_option": list(map(float, share.mean(axis=0))),
        }
        saved = reference[str(alpha)]["snapshots"][str(t)]
        for name, value in computed.items():
            wanted = saved[name]
            if isinstance(value, list):
                assert len(value) == len(wanted)
                assert all(abs(x-y) <= 1e-12 for x, y in zip(value, wanted)), (alpha,t,name)
            else:
                assert abs(value-wanted) <= 1e-12, (alpha,t,name,value,wanted)
            verified += 1
        print(f"alpha={alpha:.1f}, t={t}, H={computed['mean_concentration']:.10f} — verified")
assert verified == 60
print(f"PASS: {verified} saved summary fields reproduced to <=1e-12 from the recorded simulation code path.")
