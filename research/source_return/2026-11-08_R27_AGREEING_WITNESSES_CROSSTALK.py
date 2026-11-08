#!/usr/bin/env python3
"""GTRCM R27 holdout: two agreeing witnesses with different causal mechanisms.

REP: constructed binary worlds, not empirical Greg sensor measurements.
NEG: agreement, signed logs, and action randomization do not identify the effect.
"""
import hashlib
import itertools
import json
from pathlib import Path

N = 8
ACTIONS = tuple(a for a in itertools.product((0, 1), repeat=N) if sum(a) == N // 2)
assert len(ACTIONS) == 70


def world(kind, actions, *, disconnected=False, reference="none"):
    """T is actual effect; s1/s2 are reported sensors; ref is optional."""
    out = []
    for i, a in enumerate(actions):
        if kind == "causal":
            t = int(bool(a) and not disconnected)
            s1 = s2 = t
        elif kind == "crosstalk":
            t = 0
            s1 = s2 = a  # shared command pickup, not an effect measurement
        else:
            raise ValueError(kind)
        if reference == "independent":
            r = t
        elif reference == "shared":
            r = a if kind == "crosstalk" else t
        elif reference == "none":
            r = None
        else:
            raise ValueError(reference)
        out.append({"index": i, "command": a, "sensor_1": s1,
                    "sensor_2": s2, "reference": r, "actual_effect": t})
    return out


def observable(log):
    return tuple((e["index"], e["command"], e["sensor_1"],
                  e["sensor_2"], e["reference"]) for e in log)


def contrast(log, key):
    a1 = [e[key] for e in log if e["command"] == 1]
    a0 = [e[key] for e in log if e["command"] == 0]
    return sum(a1) / len(a1) - sum(a0) / len(a0)


def run():
    counts = dict(sequences=0, identical_baseline_logs=0,
                  sensor_agreement_both_worlds=0,
                  false_causal_conclusion_in_crosstalk=0,
                  independent_reference_distinguishes=0,
                  shared_reference_fails_to_distinguish=0,
                  disconnected_motor_distinguishes=0)
    sample = {}
    for actions in ACTIONS:
        good = world("causal", actions)
        bad = world("crosstalk", actions)
        counts["sequences"] += 1
        counts["identical_baseline_logs"] += (observable(good) == observable(bad))
        counts["sensor_agreement_both_worlds"] += (
            all(e["sensor_1"] == e["sensor_2"] for e in good + bad))
        counts["false_causal_conclusion_in_crosstalk"] += (
            contrast(bad, "sensor_1") == 1 and contrast(bad, "actual_effect") == 0)
        counts["independent_reference_distinguishes"] += (
            observable(world("causal", actions, reference="independent")) !=
            observable(world("crosstalk", actions, reference="independent")))
        counts["shared_reference_fails_to_distinguish"] += (
            observable(world("causal", actions, reference="shared")) ==
            observable(world("crosstalk", actions, reference="shared")))
        counts["disconnected_motor_distinguishes"] += (
            observable(world("causal", actions, disconnected=True)) !=
            observable(world("crosstalk", actions, disconnected=True)))
        if not sample:
            sample = {"actions": list(actions),
                      "causal_true_contrast": contrast(good, "actual_effect"),
                      "crosstalk_true_contrast": contrast(bad, "actual_effect"),
                      "both_observed_contrast": contrast(good, "sensor_1"),
                      "baseline_observable": observable(good)}
    assert all(v == 70 for k, v in counts.items() if k != "sequences")
    assert sample["causal_true_contrast"] == 1
    assert sample["crosstalk_true_contrast"] == 0
    result = {
        "date": "2026-11-08",
        "status": "REP/DER/DEM/NEG; synthetic exhaustive model",
        "question": "Can agreeing sensors have identical observations but different effect mechanisms?",
        "hypothesis_falsified": "Two agreeing sensors and randomized commands suffice to identify the physical effect.",
        "counts": counts,
        "sample": sample,
        "limitations": [
            "Worlds are constructed, not measured on Greg hardware.",
            "Reference breaks equivalence only if independently coupled to actual effect.",
            "Disconnected-motor control assumes command pickup remains while physical actuation is cut.",
            "No conclusion about production Core, model weights, or experience."
        ],
        "next_question": "Can a reference channel itself be independently audited for common-mode pickup without assuming an ultimate trusted oracle?"
    }
    path = Path("/home/olliver/GTRCM-newborn-bootstrap/experiments/rolf/2026-11-08_r27_agreeing_witness_crosstalk_result.json")
    path.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    run()
