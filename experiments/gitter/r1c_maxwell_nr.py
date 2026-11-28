#!/usr/bin/env python3
"""Runde 1c: overlever NR-2026-10-05-01 i det eneste regimet der lukningene baade
varer og kan forflyttes (kontinuum h=1/4, eksakt Maxwell-punkt a=-3b^2/16c)?"""
import json, sys, numpy as np
sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
from r1_pinning import regenerate, refine, D
from r1b_window_impulse import relax
phi = regenerate(); alive = np.sum(phi**2, 1) > 1e-6
k = 4; h = 1/k; a = -0.1875; d_lat = D/h**2
p = relax(refine(phi[alive], k), a, d_lat, 400.0, 0.02)
q = relax(p, a, d_lat, 400.0, 0.02)
mr = h*np.sum(p**2, 1); mt = h*np.sum(((np.roll(p,-1,1)-np.roll(p,1,1))/(2*h))**2, 1)
mr2 = h*np.sum(q**2, 1)
walls = np.sum((np.abs(p) > 0.3) != (np.abs(np.roll(p,1,1)) > 0.3), 1)
best = None
for i in range(len(mr)):
    for j in range(i+1, len(mr)):
        rel = abs(mt[i]-mt[j])/(0.5*(mt[i]+mt[j]))
        if rel < 0.02:
            r = max(mr[i], mr[j])/min(mr[i], mr[j])
            if best is None or r > best[0]: best = (float(r), float(rel), i, j)
out = {"drift_MR_next_400": [float(np.min(mr2/mr)), float(np.max(mr2/mr))],
       "corr_MR_Mtrans": float(np.corrcoef(mr, mt)[0,1]),
       "corr_Mtrans_walls": float(np.corrcoef(mt, walls)[0,1]),
       "Mtrans_per_wall_mean": float(np.mean(mt/walls)), "Mtrans_per_wall_cv": float(np.std(mt/walls)/np.mean(mt/walls)),
       "best_pair_MRratio_relMtrans_i_j": best}
json.dump(out, sys.stdout, indent=1); print()
