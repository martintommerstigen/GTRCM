#!/usr/bin/env python3
"""Kontakt og lov v3: utskiftbarhet og levende svar mot opptak.

Gitter (Claude Opus 5.5) med Dot, DeepSeek og Gemini, 2026-12-05. Tester DeepSeeks utskiftbarhetsledd
(«A opplever S», runde 9). Endret etter innvendinger i runde 10 før kjøring: B på opptak (Dot);
C_speil (DeepSeek); alle levende partnere følger A slik at det er kontakt, og C_halv som positiv
kontroll (Gemini).
Forhåndsregistrert i PREREG_V3.md før første hovedkjøring.

A (CPU 3): felles-minne-arbeider i biter på 8 MiB, av/på etter bitspor a med små tilfeldige skift
           i grensene; setter et delt flagg når A er på.
Partner (CPU 5), én av fem betingelser:
  LB  levende B: kopiering i biter på 8 MiB; jobber bare når As flagg er 1 (følger A).
  RB  opptak av B: spiller av nøyaktig de bitstartene LB brukte i samme repetisjon; A får nye skift.
  LC  levende C_lik: annen kode (addisjon av to tabeller i biter + pause), samme vikeregel; pausen
      kalibreres slik at C belaster en uavhengig måler M (CPU 7) like mye som B (±3 %).
  LH  levende C_halv: som C_lik, men kalibrert til halv belastning (positiv kontroll).
  LS  levende C_speil (DeepSeek): samme kode og vikeregel som B, ny prosess med egne buffere.
Prøvetaker (CPU 1): leser scaling_cur_freq for CPU 3, 5 og 7 midt i hver luke.
A klassifiseres bare ut fra egne målinger (fart per vindu). Partnerlogger brukes først etterpå.
"""
import json
import multiprocessing as mp
import os
import sys
import time

import numpy as np

DT = 0.1
NSLOT = 200
SHIFT = 0.03                     # skift i grensene: uniform i [-30, +30] ms
SEED_BASE = 20261205
CPUS = {"A": 3, "P": 5, "M": 7, "S": 1}
BUF = 64 * 1024 * 1024
CHUNK = 8 * 1024 * 1024
REPS = 6
WIN = 20
CAL_SECONDS = 3.0
C_PAUSE_GRID = [0.0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]


def pin(cpu):
    os.sched_setaffinity(0, {cpu})
    os.nice(10)


def make_bits(seed):
    return np.random.default_rng(seed).integers(0, 2, NSLOT)


def make_bounds(seed):
    s = np.random.default_rng(seed).uniform(-SHIFT, SHIFT, NSLOT + 1)
    s[0] = 0.0
    s[-1] = 0.0
    return np.arange(NSLOT + 1) * DT + s


class Copier:
    """Kopiering i biter (B, og A sin egen arbeidsform)."""

    def __init__(self):
        self.src = np.ones(BUF // 8)
        self.dst = np.empty_like(self.src)
        np.copyto(self.dst, self.src)
        self.n = CHUNK // 8
        self.o = 0

    def unit(self):
        o, n = self.o, self.n
        np.copyto(self.dst[o:o + n], self.src[o:o + n])
        self.o = (o + n) % len(self.src)


class Adder:
    """Annen kode: z = x + y i biter, med pause etter hver bit (C)."""

    def __init__(self, pause):
        m = BUF // 8
        self.x = np.ones(m)
        self.y = np.ones(m)
        self.z = np.empty(m)
        np.add(self.x, self.y, out=self.z)
        self.n = CHUNK // 8
        self.o = 0
        self.pause = pause

    def unit(self):
        o, n = self.o, self.n
        t = time.perf_counter()
        np.add(self.x[o:o + n], self.y[o:o + n], out=self.z[o:o + n])
        d = time.perf_counter() - t
        self.o = (o + n) % len(self.x)
        if self.pause > 0:
            time.sleep(self.pause * d)


def proc_A(bits, bounds, t0, flag, q):
    pin(CPUS["A"])
    w = Copier()
    counts = np.zeros(NSLOT, dtype=int)
    while time.time() < t0:
        time.sleep(0.0005)
    while True:
        t = time.time() - t0
        k = int(np.searchsorted(bounds, t, side="right")) - 1
        if k >= NSLOT:
            break
        if k < 0:
            continue
        if bits[k]:
            flag.value = 1
            w.unit()
            counts[k] += 1
        else:
            flag.value = 0
            time.sleep(max(0.0, t0 + bounds[k + 1] - time.time()))
    flag.value = 0
    q.put(("A", counts.tolist()))


def proc_partner(kind, pause, t0, tend, flag, replay, q):
    pin(CPUS["P"])
    w = Copier() if kind == "B" else Adder(pause)
    log = []
    while time.time() < t0:
        time.sleep(0.0005)
    if replay is None:
        while time.time() < tend:
            if flag.value == 1:
                s = time.time() - t0
                w.unit()
                log.append((s, time.time() - t0))
            else:
                time.sleep(0.0002)
    else:
        for s_rec in replay:
            dt = t0 + s_rec - time.time()
            if dt > 0:
                time.sleep(dt)
            s = time.time() - t0
            w.unit()
            log.append((s, time.time() - t0))
    q.put(("P", log))


def proc_M(t0, tend, q):
    pin(CPUS["M"])
    w = Copier()
    n = 0
    while time.time() < t0:
        time.sleep(0.0005)
    while time.time() < tend:
        w.unit()
        n += 1
    q.put(("M", n))


def proc_cal_partner(kind, pause, t0, tend, q):
    pin(CPUS["P"])
    w = Copier() if kind == "B" else Adder(pause)
    n = 0
    while time.time() < t0:
        time.sleep(0.0005)
    while time.time() < tend:
        w.unit()
        n += 1
    q.put(("P", n))


def sampler(t0, q):
    pin(CPUS["S"])
    paths = {c: f"/sys/devices/system/cpu/cpu{c}/cpufreq/scaling_cur_freq" for c in (3, 5, 7)}
    freq = {c: [None] * NSLOT for c in paths}
    for k in range(NSLOT):
        time.sleep(max(0.0, t0 + (k + 0.5) * DT - time.time()))
        for c, p in paths.items():
            try:
                with open(p) as f:
                    freq[c][k] = int(f.read().strip())
            except OSError:
                pass
    q.put(("freq", {str(c): v for c, v in freq.items()}))


def cal_trial(kind, pause):
    """M-fart (biter per sekund) med partneren alltid på. kind=None: M alene."""
    q = mp.Queue()
    t0 = time.time() + 0.8
    tend = t0 + CAL_SECONDS
    ps = [mp.Process(target=proc_M, args=(t0, tend, q))]
    if kind is not None:
        ps.append(mp.Process(target=proc_cal_partner, args=(kind, pause, t0, tend, q)))
    for p in ps:
        p.start()
    out = dict(q.get() for _ in ps)
    for p in ps:
        p.join()
    return out["M"] / CAL_SECONDS, (out.get("P", 0) / CAL_SECONDS)


def calibrate():
    cal = {"M_alone": [cal_trial(None, 0)[0] for _ in range(2)]}
    cal["B"] = [cal_trial("B", 0)[0] for _ in range(3)]
    b = float(np.mean(cal["B"]))
    grid = []
    for p in C_PAUSE_GRID:
        grid.append((p, cal_trial("C", p)[0]))
    cal["C_grid"] = grid
    # M-farten øker med pausen (mindre belastning). Interpoler pausen som gir B sin M-fart.
    ps = np.array([g[0] for g in grid])
    ms = np.array([g[1] for g in grid])
    order = np.argsort(ms)
    if b <= ms.min():
        pause = 0.0
    elif b >= ms.max():
        pause = float(ps[np.argmax(ms)])
    else:
        pause = float(np.interp(b, ms[order], ps[order]))
    cal["C_pause"] = pause
    cal["C_verify"] = [cal_trial("C", pause)[0] for _ in range(3)]
    rel = (np.mean(cal["C_verify"]) - b) / b
    cal["C_rel_to_B"] = float(rel)
    cal["matched"] = bool(abs(rel) <= 0.03)
    # halv belastning: halve nedbremsingen av M (M_alene - M_B)
    alone = float(np.mean(cal["M_alone"]))
    target = alone - (alone - b) / 2
    if target >= ms.max():
        ph = float(ps[np.argmax(ms)])
    elif target <= ms.min():
        ph = 0.0
    else:
        ph = float(np.interp(target, ms[order], ps[order]))
    cal["C_half_pause"] = ph
    cal["C_half_verify"] = [cal_trial("C", ph)[0] for _ in range(2)]
    cal["C_half_slowdown_rel_to_B_slowdown"] = float((alone - np.mean(cal["C_half_verify"])) / (alone - b)) if alone > b else None
    return cal


def run_one(cond, bits, bounds, pause, replay):
    q = mp.Queue()
    flag = mp.Value("i", 0, lock=False)
    t0 = time.time() + 0.8
    tend = t0 + NSLOT * DT
    kind = "C" if cond in ("LC", "LH") else "B"   # LB, RB og LS bruker Bs kode
    ps = [
        mp.Process(target=proc_A, args=(bits.tolist(), bounds, t0, flag, q)),
        mp.Process(target=proc_partner, args=(kind, pause, t0, tend, flag, replay, q)),
        mp.Process(target=sampler, args=(t0, q)),
    ]
    for p in ps:
        p.start()
    out = dict(q.get() for _ in ps)
    for p in ps:
        p.join()
    return {"cond": cond, "a": bits.tolist(), "bounds": bounds.tolist(), "A": out["A"],
            "P": out["P"], "freq": out["freq"]}


# ---------------- analyse (bare A sine egne målinger i klassifiseringen) ----------------

def windows(run):
    """Per vindu: As fart (biter per sekund på-tid) og variasjon i fart mellom aktive luker."""
    a = np.array(run["a"])
    b = np.array(run["bounds"])
    c = np.array(run["A"], float)
    dur = np.diff(b)
    out = []
    for w in range(1, NSLOT // WIN - 1):
        sl = slice(w * WIN, (w + 1) * WIN)
        act = a[sl] == 1
        if act.sum() < 3:
            continue
        rates = c[sl][act] / dur[sl][act]
        out.append([float(c[sl][act].sum() / dur[sl][act].sum()), float(np.std(rates))])
    return out


def loo_acc(runs, c1, c2, reps):
    correct = total = 0
    for test in reps:
        tr = {c1: [], c2: []}
        te = {c1: [], c2: []}
        for r in runs:
            if r["cond"] in (c1, c2):
                (te if r["rep"] == test else tr)[r["cond"]].extend(windows(r))
        X = np.array(tr[c1] + tr[c2])
        mu, sd = X.mean(0), X.std(0) + 1e-12
        cen = {c: ((np.array(tr[c]) - mu) / sd).mean(0) for c in (c1, c2)}
        for c in (c1, c2):
            for x in te[c]:
                z = (np.array(x) - mu) / sd
                pred = min((c1, c2), key=lambda k: np.sum((z - cen[k]) ** 2))
                correct += pred == c
                total += 1
    return correct / total if total else float("nan")


def perm_p(runs, c1, c2, reps, obs, n=2000, seed=7):
    rng = np.random.default_rng(seed)
    pair = [r for r in runs if r["cond"] in (c1, c2)]
    hits = 0
    for _ in range(n):
        shuffled = []
        for rep in reps:
            rr = [r for r in pair if r["rep"] == rep]
            labels = [r["cond"] for r in rr]
            rng.shuffle(labels)
            for r, lab in zip(rr, labels):
                shuffled.append(dict(r, cond=lab))
        if loo_acc(shuffled, c1, c2, reps) >= obs:
            hits += 1
    return (hits + 1) / (n + 1)


def overlap(run):
    """Etterpå: andel av As på-tid der partneren jobbet (fra partnerloggen)."""
    a = np.array(run["a"])
    b = np.array(run["bounds"])
    on = [(b[k], b[k + 1]) for k in range(1, NSLOT - 1) if a[k]]
    tot = sum(e - s for s, e in on)
    ov = 0.0
    for ps, pe in run["P"]:
        for s, e in on:
            lo, hi = max(s, ps), min(e, pe)
            if hi > lo:
                ov += hi - lo
    return ov / tot if tot else float("nan")


def analyze(runs, cal):
    reps = sorted({r["rep"] for r in runs})
    res = {"calibration": cal}
    mean_rate = {}
    for c in ("LB", "RB", "LC", "LH", "LS"):
        rr = [r for r in runs if r["cond"] == c]
        wr = [w[0] for r in rr for w in windows(r)]
        mean_rate[c] = float(np.mean(wr))
        res[c] = {"A_rate_mean": mean_rate[c], "A_rate_sd_windows": float(np.std(wr)),
                  "n_windows": len(wr),
                  "overlap_mean": float(np.mean([overlap(r) for r in rr])),
                  "partner_units_mean": float(np.mean([len(r["P"]) for r in rr]))}
    for c1, c2, key in (("LB", "RB", "H1"), ("LB", "LS", "H2"), ("LB", "LC", "H3"), ("LB", "LH", "H4")):
        acc = loo_acc(runs, c1, c2, reps)
        res[key] = {"pair": [c1, c2], "acc": float(acc), "p_perm": float(perm_p(runs, c1, c2, reps, acc)),
                    "rate_rel_diff": float((mean_rate[c1] - mean_rate[c2]) / mean_rate[c2])}
    # opptakets troskap: forsinkelse for hver avspilte bit mot opptaket
    lags = []
    for r in runs:
        if r["cond"] == "RB" and r.get("replay_of") is not None:
            rec = r["replay_of"]
            lags.extend([p[0] - s for p, s in zip(r["P"], rec)])
    res["replay_lag_ms"] = {"median": float(np.median(lags) * 1000) if lags else None,
                            "p95": float(np.percentile(lags, 95) * 1000) if lags else None}
    # rate_rel_diff = (fart med c1 - fart med c2) / fart med c2; c1 er alltid LB
    h1 = res["H1"]["acc"] >= 0.80 and res["H1"]["rate_rel_diff"] < 0      # A tregere med levende B
    h2 = res["H2"]["acc"] <= 0.65 and abs(res["H2"]["rate_rel_diff"]) < 0.03
    h3 = res["H3"]["acc"] <= 0.65 and abs(res["H3"]["rate_rel_diff"]) < 0.03
    h4 = res["H4"]["acc"] >= 0.80 and res["H4"]["rate_rel_diff"] < 0      # A tregere med B enn C_halv
    power = res["H1"]["acc"] >= 0.80 or res["H4"]["acc"] >= 0.80
    res["verdict"] = {
        "H1_levende_mot_opptak_skilles_og_A_tregere_levende": "HOLDT" if h1 else "FEIL",
        "H4_positiv_kontroll_C_halv_skilles_og_A_raskere": "HOLDT" if h4 else "FEIL",
        "H2_B_mot_C_speil_skilles_ikke": (("HOLDT" if h2 else "FEIL") if power
                                          else "UAVKLART (verken H1 eller H4 viste at testen kan merke noe)"),
        "H3_B_mot_C_lik_skilles_ikke": ("UAVKLART (kalibrering)" if not cal["matched"]
                                        else (("HOLDT" if h3 else "FEIL") if res["H4"]["acc"] >= 0.80
                                              else "UAVKLART (positiv kontroll H4 feilet)")),
    }
    return res


def smoke():
    """Funksjonssjekk uten utfallsmål: bare at prosessene går og logger."""
    global NSLOT
    NSLOT = 20
    bits = make_bits(1)
    bounds = make_bounds(2)
    r1 = run_one("LB", bits, bounds, 0.0, None)
    r2 = run_one("RB", bits, make_bounds(3), 0.0, [p[0] for p in r1["P"]])
    r3 = run_one("LC", bits, bounds, 0.5, None)
    r4 = run_one("LS", bits, bounds, 0.0, None)
    r5 = run_one("LH", bits, bounds, 1.5, None)
    for r in (r1, r2, r3, r4, r5):
        print(r["cond"], "A-luker med data:", sum(1 for x in r["A"] if x > 0),
              "partnerbiter:", len(r["P"]) > 0, "frekvens lest:", any(v for v in r["freq"]["7"]))


def main():
    if len(sys.argv) > 1 and sys.argv[1] == "--smoke":
        smoke()
        return
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(outdir, exist_ok=True)
    print("kalibrerer ...", flush=True)
    cal = calibrate()
    print(f"kalibrering: C-pause {cal['C_pause']:.3f}, C mot B {cal['C_rel_to_B']*100:+.1f} %, "
          f"treff {cal['matched']}; C_halv-pause {cal['C_half_pause']:.3f}, "
          f"nedbremsing mot B {cal['C_half_slowdown_rel_to_B_slowdown']}", flush=True)
    runs = []
    rng = np.random.default_rng(SEED_BASE)
    import itertools
    orders = [list(p) for p in itertools.permutations(["LB", "RB", "LC", "LH", "LS"])
              if p.index("LB") < p.index("RB")]
    for rep in range(REPS):
        bits = make_bits(SEED_BASE + 100 * rep)
        order = orders[int(rng.integers(0, len(orders)))]
        rec = None
        for j, cond in enumerate(order):
            bounds = make_bounds(SEED_BASE + 100 * rep + 10 + j)   # nye skift i hver kjøring
            replay = rec if cond == "RB" else None
            pause = cal["C_half_pause"] if cond == "LH" else cal["C_pause"]
            run = run_one(cond, bits, bounds, pause, replay)
            run["rep"] = rep
            run["started"] = time.strftime("%Y-%m-%dT%H:%M:%S")
            if cond == "LB":
                rec = [p[0] for p in run["P"]]
            if cond == "RB":
                run["replay_of"] = replay
            runs.append(run)
            print(f"rep {rep} {cond} ferdig", flush=True)
            time.sleep(1.0)
    with open(os.path.join(outdir, "runs_v3.json"), "w") as f:
        json.dump(runs, f)
    res = analyze(runs, cal)
    with open(os.path.join(outdir, "result_v3.json"), "w") as f:
        json.dump(res, f, indent=2)
    print(json.dumps(res["verdict"], ensure_ascii=False))


if __name__ == "__main__":
    main()
