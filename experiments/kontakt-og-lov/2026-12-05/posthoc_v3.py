#!/usr/bin/env python3
"""Etterpå-analyse (ikke forhåndsregistrert) av Kontakt og lov v3.
1) Forklarer overlapp (fra partnerlogg) As fart per vindu? (Dots krav: loggen brukes etterpå.)
2) Støygulv: forskjell i As gjennomsnittsfart mellom kjøringer per repetisjon.
3) Frekvens på CPU 3 per betingelse.
"""
import json
import numpy as np

runs = json.load(open("out_v3/runs_v3.json"))
NSLOT, WIN = 200, 20


def win_stats(r):
    a = np.array(r["a"]); b = np.array(r["bounds"]); c = np.array(r["A"], float)
    P = np.array(r["P"]) if r["P"] else np.zeros((0, 2))
    out = []
    for w in range(1, NSLOT // WIN - 1):
        ks = [k for k in range(w * WIN, (w + 1) * WIN) if a[k]]
        if len(ks) < 3:
            continue
        on = sum(b[k + 1] - b[k] for k in ks)
        ov = 0.0
        for k in ks:
            s, e = b[k], b[k + 1]
            if len(P):
                lo = np.maximum(P[:, 0], s); hi = np.minimum(P[:, 1], e)
                ov += np.clip(hi - lo, 0, None).sum()
        out.append((sum(c[k] for k in ks) / on, ov / on))
    return out


res = {}
for cond in ("LB", "RB", "LC", "LH", "LS"):
    rr = [r for r in runs if r["cond"] == cond]
    ws = [x for r in rr for x in win_stats(r)]
    rate = np.array([x[0] for x in ws]); ovl = np.array([x[1] for x in ws])
    f3 = [v for r in rr for v in r["freq"]["3"][1:-1] if v]
    res[cond] = {
        "run_means": [float(np.mean([x[0] for x in win_stats(r)])) for r in sorted(rr, key=lambda r: r["rep"])],
        "window_cv": float(rate.std() / rate.mean()),
        "overlap_mean": float(ovl.mean()),
        "corr_overlap_rate": float(np.corrcoef(ovl, rate)[0, 1]) if ovl.std() > 0 else None,
        "cpu3_freq_mean_MHz": float(np.mean(f3) / 1000) if f3 else None,
    }
# LB og RB sammen: forklarer overlapp fart på tvers av begge?
ws = [x for r in runs if r["cond"] in ("LB", "RB") for x in win_stats(r)]
rate = np.array([x[0] for x in ws]); ovl = np.array([x[1] for x in ws])
res["LB+RB_corr_overlap_rate"] = float(np.corrcoef(ovl, rate)[0, 1])
slope, icpt = np.polyfit(ovl, rate, 1)
res["LB+RB_fit_rate_vs_overlap"] = {"slope_per_unit_overlap": float(slope), "intercept": float(icpt)}
# støygulv: relativ forskjell LB mot LS per repetisjon
lb = res["LB"]["run_means"]; ls = res["LS"]["run_means"]
res["noise_LB_vs_LS_per_rep_pct"] = [float((x - y) / y * 100) for x, y in zip(lb, ls)]
print(json.dumps(res, indent=1))
json.dump(res, open("out_v3/posthoc_v3.json", "w"), indent=1)
