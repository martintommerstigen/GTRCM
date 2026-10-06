#!/usr/bin/env python3
"""
GTRCM Playground Simulation
---------------------------
No past. No memory. Only present configuration bias.

- Nodes are autonomous
- Play is local interaction
- "Memory" = hysteresis in current state
- No logs, no replay, no identity
"""

import numpy as np
import time

# ----------------------------
# Configuration
# ----------------------------

N_NODES = 256
DT = 0.05
STEPS = 6000

NOISE_LEVEL = 0.02
COUPLING = 0.08
HOMEOSTATIC_TARGET = 0.35
HOMEOSTATIC_GAIN = 0.04

PRINT_EVERY = 100


# ----------------------------
# Node Field
# ----------------------------

class NodeField:
    def __init__(self, n):
        # Present-only state
        self.state = np.random.rand(n)

        # Hysteresis bias (this *is* "memory")
        self.bias = np.zeros(n)

    def step(self):
        # Local interaction (play)
        interaction = np.roll(self.state, 1) + np.roll(self.state, -1)
        interaction *= 0.5

        # Noise (novelty)
        noise = np.random.normal(0.0, NOISE_LEVEL, size=self.state.shape)

        # Homeostatic correction (slow)
        homeo = HOMEOSTATIC_GAIN * (HOMEOSTATIC_TARGET - self.state)

        # Update bias (plasticity without history)
        self.bias += 0.01 * (self.state - self.bias)

        # State update
        self.state += (
            COUPLING * (interaction - self.state)
            + noise
            + homeo
            + self.bias * 0.02
        )

        # Clamp (material bounds)
        self.state = np.clip(self.state, 0.0, 1.0)

    def metrics(self):
        entropy = np.var(self.state)
        coherence = np.mean(np.abs(np.diff(self.state)))
        apathetic = np.sum(np.abs(self.state - HOMEOSTATIC_TARGET) < 0.01)
        return entropy, coherence, apathetic


# ----------------------------
# Simulation Loop
# ----------------------------

def run():
    field = NodeField(N_NODES)

    print("\n--- GTRCM PLAYGROUND START ---\n")

    for t in range(STEPS):
        field.step()

        if t % PRINT_EVERY == 0:
            entropy, coh, apathetic = field.metrics()
            print(
                f"t={t*DT:6.1f} | "
                f"entropy={entropy:.3f} | "
                f"mean_coh={coh:.3f} | "
                f"apathetic={apathetic}"
            )

        time.sleep(0.001)

    print("\n--- GTRCM PLAYGROUND END ---\n")


if __name__ == "__main__":
    run()
