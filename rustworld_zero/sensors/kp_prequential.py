#!/usr/bin/env python3
"""R64 prequential GTRCM test: does retained Kp history beat persistence?

Strictly chronological 3h next-observation prediction. No future data is
used for any prediction. Baselines: persistence and trailing arithmetic
mean. Adaptive AR1 estimates its shrinkage only from earlier observed pairs.
A permuted-training response negative control tests provenance dependence.
The result is NOT a trained GPT model and NOT proof of physical law.
"""
import argparse
import hashlib
import json
import math
from pathlib import Path
import random
from statistics import mean
from datetime import datetime, timezone

WARMUP = 12
RIDGE = 4.0
SEED = 2602


def load(witness):
    raw = (witness / "raw_noaa_kp.json").read_bytes()
    receipt = json.loads((witness / "witness_receipt.json").read_bytes())
    if hashlib.sha256(raw).hexdigest() != receipt.get("data_sha256"):
        raise ValueError("Witness data hash mismatch")
    rows = json.loads(raw)
    y = []
    previous = None
    for r in rows:
        t = datetime.fromisoformat(r["time_tag"].replace("Z", "+00:00"))
        if t.tzinfo is None:
            t = t.replace(tzinfo=timezone.utc)
        if previous and (t - previous).total_seconds() != 3 * 3600:
            raise ValueError("not a complete 3-hour adjacent sequence")
        previous = t
        v = r["Kp"]
        if type(v) not in (int, float) or not math.isfinite(v) or not 0 <= v <= 9:
            raise ValueError("invalid Kp")
        y.append(float(v))
    if len(y) <= WARMUP + 15:
        raise ValueError("insufficient out-of-sample rows")
    return y, receipt


def prediction(history, corrupt=False, iteration=0):
    """Predict next y, given observed history through current time."""
    if len(history) < 3:
        raise ValueError("insufficient training")
    x = history[:-1]
    target = history[1:]
    mu = mean(history)
    if corrupt:
        # Broken provenance: randomly reassign past responses to past causes.
        # This test is frozen and reproducible; not a proper real-world null.
        target = target[:]
        random.Random(SEED + iteration).shuffle(target)
    num = sum((a - mu) * (b - mu) for a, b in zip(x, target))
    den = sum((a - mu) ** 2 for a in x) + RIDGE
    alpha = max(0.0, min(1.0, num / den))
    yhat = mu + alpha * (history[-1] - mu)
    return yhat, alpha


def score(y):
    outcomes = []
    for t in range(WARMUP, len(y) - 1):
        seen = y[:t+1]  # only observations available BEFORE the future Kp
        truth = y[t+1]
        p, a = prediction(seen, iteration=t)
        damaged, _ = prediction(seen, corrupt=True, iteration=t)
        outcomes.append({
            "t": t, "truth": truth, "persistence": seen[-1],
            "trailing_mean_8": mean(seen[-8:]),
            "learned_ar1": p, "corrupt_pairing": damaged, "alpha": a,
        })
    keys = ["persistence", "trailing_mean_8", "learned_ar1", "corrupt_pairing"]
    losses = {k: [abs(x[k] - x["truth"]) for x in outcomes] for k in keys}
    summaries = {
        k: {"mae": round(mean(v), 6),
            "rmse": round(math.sqrt(mean([(o[k] - o["truth"]) ** 2 for o in outcomes])), 6)}
        for k, v in losses.items()
    }
    delta = [a - b for a, b in zip(losses["persistence"], losses["learned_ar1"])]
    # Moving-block bootstrap accounts partially for temporal correlation.
    blocks = [delta[i:i+4] for i in range(len(delta)-3)]
    rng = random.Random(SEED)
    diffs = []
    for _ in range(2500):
        seq = []
        while len(seq) < len(delta):
            seq.extend(rng.choice(blocks))
        diffs.append(mean(seq[:len(delta)]))
    diffs.sort()
    lo, hi = diffs[int(.025*len(diffs))], diffs[int(.975*len(diffs))]
    return {
        "protocol": "R64-prequential-Kp-horizon-3h-v1",
        "warmup_observations": WARMUP + 1,
        "tested_predictions": len(outcomes),
        "horizon_hours": 3,
        "ridge": RIDGE,
        "results": summaries,
        "mae_delta_persistence_minus_learning": round(mean(delta), 6),
        "paired_block_bootstrap_delta_95": [round(lo, 6), round(hi, 6)],
        "outcome": "LEARNER_BETTER" if mean(delta)>0 else "PERSISTENCE_BETTER",
        "last_alpha": round(outcomes[-1]["alpha"], 6),
        "no_future_leakage": True,
        "test_limit": "7.75 days of one NOAA Kp time series, not independent replication",
    }


def selftest():
    seq = [float((i*7 % 17) / 4) for i in range(35)]
    one = score(seq)
    two = score(seq)
    assert one == two
    assert one["tested_predictions"] == 22
    assert len(one["paired_block_bootstrap_delta_95"]) == 2
    print('{"stage":"R64_SELFTEST_PASS","negative_control":"permuted_training_pairs"}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["selftest", "run"])
    ap.add_argument("--witness", type=Path)
    ap.add_argument("--output", type=Path)
    a = ap.parse_args()
    if a.mode == "selftest":
        selftest()
        return
    if not a.witness or not a.output:
        ap.error("run requires --witness and --output")
    y, receipt = load(a.witness)
    result = score(y)
    result["data_sha256"] = receipt["data_sha256"]
    result["genesis"] = receipt["genesis_id"]
    result["recipient"] = receipt["effective_recipient_id"]
    result["last_time_utc"] = receipt["last_time_utc"]
    result["observations"] = len(y)
    blob = (json.dumps(result, sort_keys=True, indent=2) + "\n").encode()
    # Never overwrite a previously frozen experiment outcome.
    with a.output.open("xb") as out:
        out.write(blob)
    print(json.dumps(result, sort_keys=True))


if __name__ == "__main__":
    main()
