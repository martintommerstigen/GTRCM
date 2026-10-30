#!/usr/bin/env python3
"""525 / GTRCM: causal inquiry versus random, cyclic and fixed probes.

This is a CONTROLLED LAB with an external analyst-coded question-selection
strategy. It is NOT autonomous AI curiosity, sentience or a universal law.
The trial environment mirrors the chosen ContinuityRule, not empirical Gaia.

What an inquirer receives: noisy (cos(phi0), sin(phi0), coherence), all
obtainable from the limited HuginWire32 observation. Hidden: which one of
four internal sensitivity registers was perturbed and its exact magnitude.

All active policies have identical number and intensity of offered impulses,
same underlying cases, seeded noise, duration and explicit resource costs.
Candidate models include index and a coarse amplitude grid; held-out actual
amplitudes lie off that grid. Assess posterior discrimination AND future
unseen-probe predictive error; compare an information-variance heuristic,
random probes, cyclic probes, and always-probing channel 0.

Negative control: a deliberately BLIND observation hides all phase and
coherence; it should yield no evidence about the hidden index.
"""
from __future__ import annotations

from collections import defaultdict
from dataclasses import dataclass
from copy import deepcopy
from itertools import product
from math import cos, sin, log, exp, sqrt, isfinite
from pathlib import Path
import argparse
import json
import random
import statistics
import sys
from datetime import datetime, timezone

from curiosity_probe_lab import State, measure, advance, receive

BASE_SENS = (0.91, 1.14, 0.83, 1.07)
PHASE_PROFILES = {
    "symmetric": (1.0, 1.0, 1.0, 1.0),
    "original525": (0.16, 1.05, 2.52, 4.60),
    "asymmetric": (0.20, 1.20, 2.20, 4.20),
}
INITIAL_PHASES = PHASE_PROFILES["symmetric"]
# Hidden parameter not on the candidate grid in the held-out worlds.
CANDIDATE_AMPS = (0.20, 0.35, 0.50)
HELDOUT_AMPS = (0.24, 0.31, 0.43)
BUDGET = 6
STEPS_PER_QUESTION = 4
INTENSITY = 0.60
OBS_SIGMA = 0.025
SENSOR_CHANNELS = 4


@dataclass
class Candidate:
    channel: int
    amplitude: float
    state: State
    weight: float
    log_weight: float


def make_state(channel: int, amplitude: float) -> State:
    state = State(
        phases=list(INITIAL_PHASES),
        sensitivity=list(BASE_SENS),
        trace=[0.0] * 4,
    )
    state.sensitivity[channel] += amplitude
    measure(state)
    return state


def visible(s: State, blind: bool) -> tuple[float, ...]:
    if blind:
        # Energy ONLY: equal for all hidden sensitivities in this chosen
        # model. Earlier "energy/lastEffect" was NOT a blind control:
        # lastEffect depends on permeability, which depends on entropy,
        # so it leaks hidden relational differences after repeated steps.
        return (s.energy,)
    return (cos(s.phases[0]), sin(s.phases[0]), s.coherence)


def step(state: State, requested_channel: int | None) -> State:
    state = deepcopy(state)
    if requested_channel is not None:
        impulse = [0.0] * SENSOR_CHANNELS
        impulse[requested_channel] = 1.0
        assert receive(state, impulse, INTENSITY)
    for _ in range(STEPS_PER_QUESTION):
        advance(state)
    return state


def normalize(weights: list[float]) -> list[float]:
    total = sum(weights)
    if total <= 0.0:
        raise ArithmeticError("Zero posterior mass")
    return [v / total for v in weights]


def weighted_predictive_variance(candidates: list[Candidate], action: int,
                                 blind: bool) -> float:
    ys = [visible(step(c.state, action), blind) for c in candidates]
    ws = [c.weight for c in candidates]
    mu = [sum(w * y[k] for w, y in zip(ws, ys)) for k in range(len(ys[0]))]
    return sum(w * sum((v - center)**2 for v,center in zip(y,mu))
               for w,y in zip(ws,ys))


def expected_information_proxy(candidates: list[Candidate], action: int | None,
                               blind: bool) -> float:
    """How much a noise-free *candidate mean* would reduce uncertainty.

    Explicit approximation to expected information, NOT exact mutual
    information under the Gaussian observation noise. May fail.
    """
    ys = [visible(step(c.state, action), blind) for c in candidates]
    n = len(candidates)
    prior = [c.weight for c in candidates]
    prior_h = -sum(w * log(w) for w in prior if w > 0)
    expected_h = 0.0
    for i in range(n):
        if prior[i] < 1e-14:
            continue
        logits = [
            c.log_weight - sum((u-v)**2 for u,v in zip(ys[i],ys[j]))
            / (2 * OBS_SIGMA**2)
            for j,c in enumerate(candidates)
        ]
        peak = max(logits)
        normalizer = peak + log(sum(exp(v-peak) for v in logits))
        posterior = [exp(v-normalizer) for v in logits]
        entropy = -sum(w * log(w) for w in posterior if w > 0)
        expected_h += prior[i] * entropy
    return max(0.0, prior_h - expected_h)


def choose(policy: str, candidates: list[Candidate], round_index: int,
           rng: random.Random, blind: bool) -> int:
    if policy == "silent":
        return None
    if policy == "info":
        baseline = expected_information_proxy(candidates, None, blind)
        values = [expected_information_proxy(candidates, j, blind)
                  for j in range(SENSOR_CHANNELS)]
        best = max(range(SENSOR_CHANNELS), key=lambda k: values[k])
        # Chosen prior to running the benchmark; 0.02 nats is a
        # heuristic cost threshold, not a measured physical cost ratio.
        if values[best] - baseline <= 0.02:
            return None
        return best
    if policy == "random":
        return rng.randrange(SENSOR_CHANNELS)
    if policy == "cyclic":
        return round_index % SENSOR_CHANNELS
    if policy == "fixed0":
        return 0
    if policy in ("variance", "defer"):
        choices = [
            weighted_predictive_variance(candidates, action, blind)
            for action in range(SENSOR_CHANNELS)
        ]
        best = max(range(SENSOR_CHANNELS), key=lambda k: choices[k])
        if policy == "defer":
            # Pre-registered minimal contrast: a query is worth spending
            # resources only when it increases predicted observation
            # dispersion beyond a noise-floor margin OVER silent sensing.
            # This is an analyst-chosen heuristic, not Core-born motivation.
            silent_information = weighted_predictive_variance(candidates, None, blind)
            if choices[best] - silent_information <= OBS_SIGMA**2:
                return None
        return best
    raise ValueError(policy)


def posterior_update(candidates: list[Candidate], action: int,
                     noisy_observation: tuple[float, ...], blind: bool) -> None:
    predicted = []
    log_weights = []
    for c in candidates:
        new_state = step(c.state, action)
        predicted.append(new_state)
        y = visible(new_state, blind)
        err = sum((a - b)**2 for a,b in zip(y, noisy_observation))
        # Persist log mass separately; exponentiation may round to zero.
        log_weights.append(c.log_weight - err / (2 * OBS_SIGMA**2))
    largest = max(log_weights)
    normalizer = largest + log(sum(exp(v - largest) for v in log_weights))
    for c, state, unnorm in zip(candidates, predicted, log_weights):
        c.state = state
        c.log_weight = unnorm - normalizer
        c.weight = exp(c.log_weight)


def score(candidates: list[Candidate], truth: State,
          truth_index: int, blind: bool) -> dict:
    channel_mass = [
        sum(c.weight for c in candidates if c.channel == k)
        for k in range(SENSOR_CHANNELS)
    ]
    predicted_channel = max(range(SENSOR_CHANNELS), key=lambda k: channel_mass[k])
    # Evaluate *counterfactual future probes* from the current state,
    # not only how much confidence a model has in its own answer.
    future_error = 0.0
    for heldout_action in range(SENSOR_CHANNELS):
        expected = [
            sum(c.weight * visible(step(c.state, heldout_action), blind)[j]
                for c in candidates)
            for j in range(len(visible(truth, blind)))
        ]
        actual = visible(step(truth, heldout_action), blind)
        future_error += sum((a-b)**2 for a,b in zip(expected,actual))
    future_error /= SENSOR_CHANNELS * len(visible(truth, blind))
    return {
        "correct": predicted_channel == truth_index,
        "posterior_true": channel_mass[truth_index],
        "brier": sum((channel_mass[k] - (k == truth_index))**2
                     for k in range(SENSOR_CHANNELS)),
        "future_rmse": sqrt(future_error),
        "channel_posterior": channel_mass,
    }


def trial(channel: int, amp: float, seed: int,
          policy: str, blind: bool) -> dict:
    truth = make_state(channel, amp)
    hypotheses = [(ch,a) for ch,a in product(range(4), CANDIDATE_AMPS)]
    candidates = [Candidate(ch, a, make_state(ch,a),
                            1 / len(hypotheses), -log(len(hypotheses)))
                  for ch,a in hypotheses]
    # Common noise is pre-generated independently of the policy;
    # dimensionality may differ with the negative-control blind sensor.
    noise_rng = random.Random(100_000 + seed + channel*11)
    noise = [[noise_rng.gauss(0,OBS_SIGMA) for _ in range(3)]
             for _ in range(BUDGET)]
    action_rng = random.Random(200_000 + seed + channel*103)
    actions = []
    for i in range(BUDGET):
        action = choose(policy, candidates, i, action_rng, blind)
        actions.append(action)
        truth = step(truth, action)
        sample = visible(truth, blind)
        noisy = tuple(y + noise[i][j] for j,y in enumerate(sample))
        posterior_update(candidates, action, noisy, blind)
    performance = score(candidates, truth, channel, blind)
    performance.update({
        "hidden_channel": channel, "heldout_amplitude": amp,
        "seed": seed, "policy": policy, "blind": blind,
        "actions": actions, "budget": BUDGET,
        "truth_energy": truth.energy, "truth_debt": truth.debt,
    })
    return performance


def summarize(data: list[dict]) -> dict:
    result = {}
    for (blind, policy) in product((False,True),
                                   ("variance","defer","info","random","cyclic","fixed0","silent")):
        group = [r for r in data if r["blind"] == blind and r["policy"] == policy]
        result[("blind_" if blind else "visible_")+policy] = {
            "episodes": len(group),
            "accuracy": statistics.mean(r["correct"] for r in group),
            "mean_true_probability": statistics.mean(r["posterior_true"] for r in group),
            "mean_brier": statistics.mean(r["brier"] for r in group),
            "mean_heldout_future_rmse": statistics.mean(r["future_rmse"] for r in group),
            "mean_energy": statistics.mean(r["truth_energy"] for r in group),
            "mean_debt": statistics.mean(r["truth_debt"] for r in group),
            "mean_probe_counts": [statistics.mean(r["actions"].count(k) for r in group)
                                  for k in range(4)],
        }
    return result


def controls():
    # The sensor-negative case is EXACTLY uninformative by construction:
    # energy and lastEffect are independent of which sensitivity changed.
    states = [make_state(k,a) for k,a in product(range(4),CANDIDATE_AMPS)]
    for probe in range(4):
        obs = [visible(step(s,probe),True) for s in states]
        assert obs.count(obs[0]) == len(obs), ("Blind sensor leaked",probe)
    # Equal *sequences* of interventions must still produce the
    # same blindness-only observation in all hidden models.
    for channel in range(4):
        tests = [make_state(k,a) for k,a in product(range(4),CANDIDATE_AMPS)]
        for _ in range(BUDGET):
            tests = [step(s,channel) for s in tests]
        samples = [visible(s,True) for s in tests]
        assert samples.count(samples[0]) == len(samples), ("Long-term leakage", channel)
    # A comparison with same hidden candidates but no actions must
    # leave the uniform channel posterior untouched.
    assert len({visible(s,False) for s in states})==1


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default=None)
    parser.add_argument("--seeds", type=int, default=8)
    parser.add_argument("--profile", choices=tuple(PHASE_PROFILES), default="symmetric")
    opts=parser.parse_args()
    assert opts.seeds>=1 and opts.seeds<=80
    global INITIAL_PHASES
    INITIAL_PHASES = PHASE_PROFILES[opts.profile]
    controls()
    data = []
    for channel, amplitude, seed, policy, blind in product(
        range(4), HELDOUT_AMPS, range(opts.seeds),
        ("variance","defer","info","random","cyclic","fixed0","silent"), (False,True)
    ):
        data.append(trial(channel,amplitude,seed,policy,blind))
    summary=summarize(data)
    result={
        "status":"PASS",
        "timestamp_utc":datetime.now(timezone.utc).isoformat(),
        "purpose":"Analyst-designed active inquiry benchmark; NOT autonomous curiosity",
        "baseline":"chosen Swift ContinuityRule mirrored in Python",
        "hidden_parameters":"one of four sensitivities increased by an off-grid amplitude",
        "candidate_grid":list(CANDIDATE_AMPS),
        "heldout_amplitudes":list(HELDOUT_AMPS),
        "budget":BUDGET,
        "initial_phase_profile":opts.profile,
        "initial_phases":list(INITIAL_PHASES),
        "steps_per_question":STEPS_PER_QUESTION,
        "observation_noise_sigma":OBS_SIGMA,
        "noise_warning":"Gaussian noise is a chosen sensor model, not actual 525 sensor noise",
        "policies":  "variance, random, cyclic, fixed0 expend 6 impulses; defer/info may decline; silent spends 0; all have same time",
        "negative_control":"blind sensor only shows energy; lastEffect leaks hidden information and is excluded",
        "episodes":len(data),
        "summary":summary,
        "per_episode":data,
    }
    output=Path(opts.out) if opts.out else Path(__file__).resolve().parents[1] / "Reports"/"active_inquiry_latest.json"
    output.parent.mkdir(parents=True,exist_ok=True)
    output.write_text(json.dumps(result,indent=2,ensure_ascii=False)+"\n")
    print("PASS",len(data),"world-policy experiments",opts.seeds,"seeds",opts.profile)
    for name,stat in summary.items():
        print(f"{name:16s} accuracy={stat['accuracy']:.3f} "
              f"true_p={stat['mean_true_probability']:.3f} "
              f"heldout_rmse={stat['mean_heldout_future_rmse']:.5f} "
              f"actions={stat['mean_probe_counts']}")
    print("RESULT",output)


if __name__ == "__main__":
    main()
