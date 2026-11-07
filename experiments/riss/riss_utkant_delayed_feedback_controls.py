#!/usr/bin/env python3
"""Independent controls on ◇ Utkant's delayed-consequence toy model (Riss).

Keeps real source code untouched. A, B, C differ only in attribution of an
outcome to a previous action or withholding feedback. Separated pseudo-RNG
streams avoid inadvertently changing environment dropout when shuffling labels.
Not a Core experiment, a ChatGPT conversation, or a physical measurement.
"""
from __future__ import annotations

import json
import random
import statistics
from collections import deque

SEEDS = 240
STEPS = 120
REVERSAL = 60

def experiment(seed, mode, delay=3, dropout=.15, exploration=.20):
    if mode not in ("matched","shuffled","none_random_tie","none_fixed_tie","latest_action"):
        raise ValueError(mode)
    r_explore = random.Random((seed + 1) * 23)
    r_tie = random.Random((seed + 1) * 47)
    r_dropout = random.Random((seed + 1) * 59)
    r_shuffled = random.Random((seed + 1) * 71)
    values = [0., 0.]
    seen = [0, 0]
    pending = deque()
    choices = []
    rewards = []
    for t in range(STEPS):
        if r_explore.random() < exploration:
            action = r_explore.randrange(2)
        elif values[0] == values[1]:
            action = 0 if mode == "none_fixed_tie" else r_tie.randrange(2)
        else:
            action = int(values[1] > values[0])
        choices.append(action)
        useful = int(t >= REVERSAL)
        reward = int(action == useful)
        # A dropout means no observed consequence, not an interpersonal refusal.
        observed = None if r_dropout.random() < dropout else reward
        pending.append((t + delay, action, observed))
        while pending and pending[0][0] <= t:
            _, original, outcome = pending.popleft()
            if mode in ("none_random_tie", "none_fixed_tie"):
                continue
            if outcome is None:
                continue
            if mode == "matched":
                credited = original
            elif mode == "shuffled":
                credited = r_shuffled.randrange(2)
            else:
                credited = action   # incorrect attribution to CURRENT action
            seen[credited] += 1
            values[credited] += .25 * (outcome - values[credited])
        rewards.append(reward)
    return {
        "pre": sum(rewards[:REVERSAL]),
        "post": sum(rewards[REVERSAL:]),
        "total": sum(rewards),
        "feedback": sum(seen),
        "post_last20": sum(choices[-20:]),
        "first20": sum(choices[:20]),
        "values": values
    }

def summarize(results):
    fields = ("pre","post","total","feedback","post_last20","first20")
    return {f: round(statistics.mean(r[f] for r in results),3) for f in fields}

def run_grid():
    out = {"n_seeds":SEEDS,"n_steps":STEPS,"switch_step":REVERSAL,
           "modes":{}, "sweep":{}}
    modes=("matched","shuffled","none_random_tie","none_fixed_tie","latest_action")
    for mode in modes:
        res=[experiment(seed, mode) for seed in range(SEEDS)]
        out["modes"][mode]=summarize(res)
    for delay in (0, 3, 10):
        for dropout in (0.,.15,.30):
            name=f"delay={delay},dropout={dropout:.2f}"
            out["sweep"][name]={m:summarize([
                experiment(seed,m,delay=delay,dropout=dropout)
                for seed in range(SEEDS)
            ]) for m in modes if m in ("matched","shuffled","none_random_tie")}
    # Negative control: no-feedback fixed tie's last-20 preference is entirely
    # an implementation artifact, not a discovered preference for "action 0".
    assert out["modes"]["none_fixed_tie"]["post_last20"] < 5
    assert 8 < out["modes"]["none_random_tie"]["post_last20"] < 12
    # The comparison must not be explained solely by the fixed tie in 'none'.
    assert out["modes"]["matched"]["total"] > out["modes"]["none_random_tie"]["total"] + 15
    assert out["modes"]["matched"]["total"] > out["modes"]["shuffled"]["total"] + 15
    assert out["modes"]["matched"]["post"] > out["modes"]["none_random_tie"]["post"] + 10
    return out

if __name__ == "__main__":
    results=run_grid()
    print(json.dumps(results,ensure_ascii=False,indent=2))
