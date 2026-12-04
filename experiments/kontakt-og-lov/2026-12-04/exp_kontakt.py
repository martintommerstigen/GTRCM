#!/usr/bin/env python3
"""Kontakt og lov: samme lokale bitspor, motsatte felles begrensninger, på ekte maskinvare.

Gitter (Claude Opus 5.5), 2026-12-04. Forhåndsregistrert i PREREG.md før første kjøring.

Tre prosesser på hver sin fysiske kjerne på Greg:
  A og B: arbeidere som i hver tidsluke (DT) enten kopierer et array (bit 1) eller sover (bit 0).
  M: måler som kopierer kontinuerlig og bare teller sine egne kopier per luke.
Regimer for bitsporene (a, b):
  S: b = a        (relativ paritet bevares; begge aktive eller begge hvilende)
  F: b = 1 - a    (relativ paritet snus; nøyaktig én aktiv)
  I: b uavhengig av a
Hvert bitspor er for seg en rettferdig mynt i alle regimer. Organisasjon:
  cache: arbeidsmengde 256 KiB (inne i L2 på 1 MiB per kjerne)
  dram:  arbeidsmengde 64 MiB (fire ganger L3 på 16 MiB)
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

DT = 0.1
NSLOT = 200
SEED_BASE = 20261204
CPUS = {"A": 3, "B": 5, "M": 7}
SIZES = {"cache": 256 * 1024, "dram": 64 * 1024 * 1024}
REGIMES = ["S", "F", "I"]
REPS = 3
WIN = 20


def make_bits(regime, seed):
    a = np.random.default_rng(seed).integers(0, 2, NSLOT)
    if regime == "S":
        b = a.copy()
    elif regime == "F":
        b = 1 - a
    else:
        b = np.random.default_rng(seed + 7).integers(0, 2, NSLOT)
    return a, b


def proc(name, cpu, nbytes, mybits, t0, q):
    os.sched_setaffinity(0, {cpu})
    os.nice(10)
    src = np.ones(nbytes // 8)
    dst = np.empty_like(src)
    np.copyto(dst, src)
    counts = np.zeros(NSLOT, dtype=int)
    while time.time() < t0:
        time.sleep(0.0005)
    while True:
        k = int((time.time() - t0) / DT)
        if k >= NSLOT:
            break
        if mybits is None or mybits[k]:
            np.copyto(dst, src)
            counts[k] += 1
        else:
            time.sleep(max(0.0, t0 + (k + 1) * DT - time.time()))
    q.put((name, counts.tolist()))


def run_one(size, regime, seed):
    a, b = make_bits(regime, seed)
    q = mp.Queue()
    t0 = time.time() + 0.8
    ps = [
        mp.Process(target=proc, args=("A", CPUS["A"], SIZES[size], a.tolist(), t0, q)),
        mp.Process(target=proc, args=("B", CPUS["B"], SIZES[size], b.tolist(), t0, q)),
        mp.Process(target=proc, args=("M", CPUS["M"], SIZES[size], None, t0, q)),
    ]
    for p in ps:
        p.start()
    out = dict(q.get() for _ in ps)
    for p in ps:
        p.join()
    return {"size": size, "regime": regime, "seed": seed, "t0": t0,
            "a": a.tolist(), "b": b.tolist(), "A": out["A"], "B": out["B"], "M": out["M"]}


def lag1(x):
    x = np.asarray(x, float)
    x = x - x.mean()
    d = (x * x).sum()
    return float((x[1:] * x[:-1]).sum() / d) if d else 0.0


def windows(run, who):
    a = np.array(run["a"])
    c = np.array(run[who])
    feats = []
    for w in range(1, NSLOT // WIN - 1):  # dropper første og siste vindu
        sl = slice(w * WIN, (w + 1) * WIN)
        if who == "M":
            feats.append(float(np.var(c[sl])))
        else:
            act = a[sl] == 1
            feats.append(float(c[sl][act].mean()) if act.any() else float("nan"))
    return feats


def loo_accuracy(runs, size, who):
    """Terskel mellom S og F lært på to repetisjoner, testet på den tredje."""
    correct = total = 0
    for test_rep in range(REPS):
        tr = {r: [] for r in ("S", "F")}
        te = {r: [] for r in ("S", "F")}
        for run in runs:
            if run["size"] != size or run["regime"] not in ("S", "F"):
                continue
            f = [x for x in windows(run, who) if not np.isnan(x)]
            (te if run["rep"] == test_rep else tr)[run["regime"]].extend(f)
        mS, mF = np.mean(tr["S"]), np.mean(tr["F"])
        thr = (mS + mF) / 2
        for r in ("S", "F"):
            for x in te[r]:
                pred = "S" if ((x > thr) == (mS > mF)) else "F"
                correct += pred == r
                total += 1
    return correct / total if total else float("nan")


def perm_p(x, y, n=5000, seed=1):
    x, y = np.asarray(x, float), np.asarray(y, float)
    obs = abs(x.mean() - y.mean())
    z = np.concatenate([x, y])
    rng = np.random.default_rng(seed)
    hits = 0
    for _ in range(n):
        rng.shuffle(z)
        hits += abs(z[: len(x)].mean() - z[len(x):].mean()) >= obs
    return (hits + 1) / (n + 1)


def analyze(runs):
    res = {}
    for size in SIZES:
        R = [r for r in runs if r["size"] == size]
        d = {}
        for reg in REGIMES:
            rr = [r for r in R if r["regime"] == reg]
            act = np.concatenate([np.array(r["A"])[np.array(r["a"]) == 1][1:-1] for r in rr])
            mvar = [float(np.var(np.array(r["M"])[1:-1])) for r in rr]
            d[reg] = {
                "A_active_mean": float(act.mean()),
                "A_active_slots": int(len(act)),
                "M_var_mean": float(np.mean(mvar)),
                "M_mean": float(np.mean([np.mean(r["M"][1:-1]) for r in rr])),
                "bits_a_freq": float(np.mean([np.mean(r["a"]) for r in rr])),
                "bits_b_freq": float(np.mean([np.mean(r["b"]) for r in rr])),
                "bits_a_lag1": float(np.mean([lag1(r["a"]) for r in rr])),
                "bits_b_lag1": float(np.mean([lag1(r["b"]) for r in rr])),
            }
        aS = np.concatenate([np.array(r["A"])[np.array(r["a"]) == 1][1:-1] for r in R if r["regime"] == "S"])
        aF = np.concatenate([np.array(r["A"])[np.array(r["a"]) == 1][1:-1] for r in R if r["regime"] == "F"])
        d["A_rel_diff_F_vs_S"] = float((aF.mean() - aS.mean()) / aS.mean())
        d["A_perm_p"] = float(perm_p(aS, aF))
        d["M_var_ratio_S_over_F"] = float(d["S"]["M_var_mean"] / d["F"]["M_var_mean"]) if d["F"]["M_var_mean"] else float("inf")
        d["acc_A_windows"] = float(loo_accuracy(R, size, "A"))
        d["acc_M_windows"] = float(loo_accuracy(R, size, "M"))
        res[size] = d
    return res


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(outdir, exist_ok=True)
    runs = []
    order_rng = np.random.default_rng(SEED_BASE)
    for rep in range(REPS):
        for size in SIZES:
            regs = list(REGIMES)
            order_rng.shuffle(regs)
            for i, reg in enumerate(regs):
                seed = SEED_BASE + 100 * rep + 10 * list(SIZES).index(size) + REGIMES.index(reg)
                run = run_one(size, reg, seed)
                run["rep"] = rep
                run["started"] = time.strftime("%Y-%m-%dT%H:%M:%S")
                runs.append(run)
                print(f"rep {rep} {size} {reg}: A={sum(run['A'])} B={sum(run['B'])} M={sum(run['M'])}", flush=True)
                time.sleep(1.0)
    with open(os.path.join(outdir, "runs.json"), "w") as f:
        json.dump(runs, f)
    res = analyze(runs)
    with open(os.path.join(outdir, "result.json"), "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
