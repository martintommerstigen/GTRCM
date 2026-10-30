#!/usr/bin/env python3
"""Paired seed-block uncertainty checks for 525 active inquiry.

The worlds (4 hidden channels x 3 off-grid amplitudes) are fixed and
the 24 random noise seeds are resampled as blocks. This is variability
over the CHOSEN SIMULATOR noise draws; not scientific confidence about
the real world or about a future autonomously curious agent.
"""
import json
import random
import statistics
from pathlib import Path

REPORTS = Path(__file__).resolve().parents[1] / "Reports"
POLICIES = ("variance", "defer", "info", "random", "cyclic", "fixed0", "silent")
PROFILES = ("symmetric", "original525", "asymmetric")
METRICS = ("correct", "future_rmse", "posterior_true")
BOOT = 2000
RNG = random.Random(20261030)


def quantile(data, q):
    data = sorted(data)
    pos = min(len(data)-1, max(0, int(q * (len(data)-1))))
    return data[pos]


def run():
    report = {"scope":"fixed model-worlds, resampling of noise seeds only",
              "bootstrap_seed":20261030,"replicates":BOOT,
              "profiles":{}}
    for profile in PROFILES:
        file=REPORTS / f"active_inquiry_{profile}_final.json"
        j=json.loads(file.read_text())
        episodes=[r for r in j["per_episode"] if not r["blind"]]
        by_key={(r["seed"],r["hidden_channel"],r["heldout_amplitude"],r["policy"]):r
                for r in episodes}
        seeds=sorted(set(r["seed"] for r in episodes))
        worlds=sorted(set((r["hidden_channel"],r["heldout_amplitude"]) for r in episodes))
        expected=len(seeds)*len(worlds)*len(POLICIES)
        assert len(episodes)==expected and len(by_key)==expected
        profile_out={"seeds":len(seeds),"fixed_worlds":len(worlds),"episodes":len(episodes),
                     "policy_means":{},"paired_differences":{}}
        for policy in POLICIES:
            matches=[v for v in episodes if v["policy"]==policy]
            profile_out["policy_means"][policy]={
                metric:statistics.mean(float(x[metric]) for x in matches)
                for metric in METRICS}
        for left,right in (("variance","random"),("variance","silent"),
                           ("info","random"),("info","silent"),
                           ("info","variance"),("defer","silent")):
            for metric in ("correct","future_rmse"):
                by_seed = {
                    seed:statistics.mean(
                        float(by_key[(seed,ch,amp,left)][metric])
                        -float(by_key[(seed,ch,amp,right)][metric])
                        for ch,amp in worlds
                    ) for seed in seeds
                }
                differences=[]
                for _ in range(BOOT):
                    picked=[RNG.choice(seeds) for _ in seeds]
                    differences.append(statistics.mean(by_seed[s] for s in picked))
                name=f"{left}_minus_{right}_{metric}"
                profile_out["paired_differences"][name]={
                    "mean":statistics.mean(by_seed.values()),
                    "bootstrap_95_interval":[quantile(differences,.025),
                                             quantile(differences,.975)],
                    "interpretation":"positive = variance higher; for future_rmse LOWER is better",
                }
        # Blind control must not become fake learning through numerical effects.
        for k,record in j["summary"].items():
            if k.startswith("blind_"):
                assert abs(record["mean_true_probability"]-.25)<1e-10, k
        report["profiles"][profile]=profile_out
    path=REPORTS/"inquiry_paired_seed_bootstrap.json"
    path.write_text(json.dumps(report,indent=2)+"\n")
    print("PASS",len(PROFILES),"profiles",BOOT,"seed-block bootstrap replicates")
    for name,section in report["profiles"].items():
        print("\n"+name,section["policy_means"])
        for c,v in section["paired_differences"].items():
            if "silent" in c or "random" in c:
                print(c,round(v["mean"],5),[round(x,5) for x in v["bootstrap_95_interval"]])
    print("RESULT",path)


if __name__=="__main__":
    run()
