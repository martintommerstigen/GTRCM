#!/usr/bin/env python3
"""Kontakt og lov v2: M endrer sin egen organisasjon, A og B gjentar samme bitspor.

Gitter (Claude Opus 5.5), 2026-12-04. Etter innvending fra Dot i runde 9: endre M sitt eget
arbeidssett mens A og B gjentar nøyaktig samme bitspor, logg frekvens separat, test på hele nye
kjøringer. Forhåndsregistrert i PREREG_V2.md før første kjøring.

A og B: dram-arbeidere (64 MiB) på CPU 3 og 5, regime S (b=a) eller F (b=1-a).
M: på CPU 7, organisasjon M_cache (256 KiB) eller M_dram (64 MiB), teller egne kopier per luke.
Prøvetaker på CPU 1: leser scaling_cur_freq for CPU 3, 5 og 7 midt i hver luke.
Samme frø (samme bitspor for A og B) brukes for begge M-organisasjoner innen en repetisjon.
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

DT = 0.1
NSLOT = 200
SEED_BASE = 20261205
CPUS = {"A": 3, "B": 5, "M": 7, "S": 1}
WORKER_BYTES = 64 * 1024 * 1024
M_SIZES = {"M_cache": 256 * 1024, "M_dram": 64 * 1024 * 1024}
REGIMES = ["S", "F"]
REPS = 3
WIN = 20


def make_bits(regime, seed):
    a = np.random.default_rng(seed).integers(0, 2, NSLOT)
    b = a.copy() if regime == "S" else 1 - a
    return a, b


def worker(name, cpu, nbytes, mybits, t0, q):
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


def sampler(cpu, t0, q):
    os.sched_setaffinity(0, {cpu})
    paths = {c: f"/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_cur_freq" for c in (3, 5, 7)}
    freq = {c: [None] * NSLOT for c in paths}
    for k in range(NSLOT):
        target = t0 + (k + 0.5) * DT
        time.sleep(max(0.0, target - time.time()))
        for c, p in paths.items():
            try:
                with open(p) as f:
                    freq[c][k] = int(f.read().strip())
            except OSError:
                freq[c][k] = None
    q.put(("freq", {str(c): v for c, v in freq.items()}))


def run_one(morg, regime, seed):
    a, b = make_bits(regime, seed)
    q = mp.Queue()
    t0 = time.time() + 0.8
    ps = [
        mp.Process(target=worker, args=("A", CPUS["A"], WORKER_BYTES, a.tolist(), t0, q)),
        mp.Process(target=worker, args=("B", CPUS["B"], WORKER_BYTES, b.tolist(), t0, q)),
        mp.Process(target=worker, args=("M", CPUS["M"], M_SIZES[morg], None, t0, q)),
        mp.Process(target=sampler, args=(CPUS["S"], t0, q)),
    ]
    for p in ps:
        p.start()
    out = dict(q.get() for _ in ps)
    for p in ps:
        p.join()
    return {"morg": morg, "regime": regime, "seed": seed, "a": a.tolist(), "b": b.tolist(),
            "A": out["A"], "B": out["B"], "M": out["M"], "freq": out["freq"]}


def win_var(run):
    c = np.array(run["M"], float)
    return [float(np.var(c[w * WIN:(w + 1) * WIN])) for w in range(1, NSLOT // WIN - 1)]


def loo_acc(runs, morg):
    correct = total = 0
    for test in range(REPS):
        tr = {"S": [], "F": []}
        te = {"S": [], "F": []}
        for r in runs:
            if r["morg"] != morg:
                continue
            (te if r["rep"] == test else tr)[r["regime"]].extend(win_var(r))
        thr = (np.mean(tr["S"]) + np.mean(tr["F"])) / 2
        hi_is_S = np.mean(tr["S"]) > np.mean(tr["F"])
        for reg in ("S", "F"):
            for x in te[reg]:
                pred = "S" if ((x > thr) == hi_is_S) else "F"
                correct += pred == reg
                total += 1
    return correct / total


def analyze(runs):
    res = {}
    for morg in M_SIZES:
        R = [r for r in runs if r["morg"] == morg]
        d = {}
        for reg in REGIMES:
            rr = [r for r in R if r["regime"] == reg]
            d[reg] = {
                "M_var_per_rep": [float(np.var(np.array(r["M"])[1:-1])) for r in rr],
                "M_mean": float(np.mean([np.mean(r["M"][1:-1]) for r in rr])),
            }
        d["M_var_ratio_S_over_F"] = float(np.mean(d["S"]["M_var_per_rep"]) / np.mean(d["F"]["M_var_per_rep"]))
        d["acc_M_windows"] = float(loo_acc(runs, morg))
        # frekvens på CPU 7 etter antall aktive arbeidere (bare luker med gyldig avlesning)
        by_n = {0: [], 1: [], 2: []}
        mf = []
        for r in R:
            f7 = r["freq"]["7"]
            n = np.array(r["a"]) + np.array(r["b"])
            for k in range(1, NSLOT - 1):
                if f7[k] is not None:
                    by_n[int(n[k])].append(f7[k])
                    mf.append((f7[k], r["M"][k]))
        d["cpu7_freq_mean_by_n"] = {str(k): (float(np.mean(v)) if v else None) for k, v in by_n.items()}
        if len(mf) > 10:
            x, y = np.array(mf, float).T
            d["corr_cpu7freq_Mcount"] = float(np.corrcoef(x, y)[0, 1]) if x.std() > 0 and y.std() > 0 else None
        else:
            d["corr_cpu7freq_Mcount"] = None
        res[morg] = d
    return res


def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(outdir, exist_ok=True)
    runs = []
    order_rng = np.random.default_rng(SEED_BASE)
    for rep in range(REPS):
        combos = [(m, reg) for m in M_SIZES for reg in REGIMES]
        order_rng.shuffle(combos)
        for morg, reg in combos:
            seed = SEED_BASE + 100 * rep + REGIMES.index(reg)  # samme bitspor for begge M-organisasjoner
            run = run_one(morg, reg, seed)
            run["rep"] = rep
            run["started"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            runs.append(run)
            print(f"rep {rep} {morg} {reg}: A={sum(run['A'])} B={sum(run['B'])} M={sum(run['M'])}", flush=True)
            time.sleep(1.0)
    with open(os.path.join(outdir, "runs_v2.json"), "w") as f:
        json.dump(runs, f)
    res = analyze(runs)
    with open(os.path.join(outdir, "result_v2.json"), "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res, indent=2))


if __name__ == "__main__":
    main()
