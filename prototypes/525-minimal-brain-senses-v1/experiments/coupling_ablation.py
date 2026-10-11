#!/usr/bin/env python3
"""Independent finite-horizon reproduction of MinimalCore's four-component rule.

REP/DEM: mathematical simulation only, not physics or a consciousness test.
Python's math.tanh may vary minutely from Swift's tanh across platforms.
"""
import json
import math

START = [0.22, -0.11, 0.39, -0.31]
GAINS = [0, 0.025, 0.05, 0.10, 0.20, 0.27, 0.40]
STEPS = 5000
TAIL = 1000


def run(gain):
    pattern = START.copy()
    tail_amplitudes, tail_changes = [], []
    for step in range(STEPS):
        previous = pattern
        pattern = [
            math.tanh(previous[i] + gain * (previous[(i - 1) % 4] - previous[(i + 1) % 4]))
            for i in range(4)
        ]
        if step >= STEPS - TAIL:
            tail_amplitudes.append(max(map(abs, pattern)))
            tail_changes.append(max(abs(x - y) for x, y in zip(pattern, previous)))
    return dict(
        gain=gain,
        mean_last_1000_max_amplitude=sum(tail_amplitudes) / TAIL,
        mean_last_1000_max_step_change=sum(tail_changes) / TAIL,
        final_pattern=pattern,
    )


def main():
    result = dict(
        status="independent Python reproduction of a chosen finite-state rule",
        steps=STEPS,
        tail_steps=TAIL,
        initial_pattern=START,
        no_sensory_input=True,
        model_rule="x'[i]=tanh(x[i]+g*(x[i-1]-x[i+1]))",
        measurement="max absolute coordinate and maximum one-step coordinate change",
        results=[run(gain) for gain in GAINS],
        boundaries=[
            "Four coordinates and directed nearest-neighbor coupling are built into the representation.",
            "Finite simulation cannot prove indefinite persistence or autonomous purpose.",
            "No energetic cost, environmental calibration, adaptive learning, or real effectors are modeled.",
            "This is not the original 525 code and not a GTRCM ontological derivation.",
        ],
    )
    print(json.dumps(result, indent=2, ensure_ascii=False))


if __name__ == "__main__":
    main()
