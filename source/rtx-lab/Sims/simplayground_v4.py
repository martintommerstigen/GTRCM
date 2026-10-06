# sim.py
# GTRCM Playground – Play-as-Metabolism
# ------------------------------------
# Invariants:
# - No memory
# - No goals
# - No rewards
# - Energy can regenerate ONLY via local relational difference ("play")
# - Regeneration is weak, temporary, and never guaranteed

import numpy as np

# --------------------
# Global constants
# --------------------

N_NODES = 1000

DT = 0.1
FIELD_DT = 5.0
T_MAX = 300.0

MAX_INFLUENCE = 0.2

# Metabolic parameters
BASE_ENERGY_DECAY = 0.001
ENTROPY_COST = 0.01

# Play parameters (the ONLY new physics)
PLAY_THRESHOLD = 0.15        # minimal local difference
PLAY_GAIN = 0.002            # very small regeneration
PLAY_PROB = 0.3              # not guaranteed

# Noise
ENTROPY_NOISE = 0.01
RESONANCE_NOISE = 0.01

# --------------------
# Helper functions
# --------------------

def clamp(x, lo, hi):
    return np.minimum(np.maximum(x, lo), hi)

def vector_variance(v):
    return np.mean(np.var(v, axis=0))

# --------------------
# Initialize nodes
# --------------------

nodes = {
    "entropy": np.random.rand(N_NODES),
    "energy": np.random.rand(N_NODES),
    "res": np.random.randn(N_NODES, 3),
    "sens": np.random.rand(N_NODES)
}

field = {
    "bg": np.zeros(3),
    "entropy": 0.0
}

ambient = {
    "stabilization": 0.0,
    "pull": np.zeros(3)
}

# --------------------
# Simulation loop
# --------------------

t = 0.0
next_field = 0.0

print("\n--- GTRCM PLAYGROUND START (PLAY-AS-METABOLISM) ---\n")

while t <= T_MAX:

    # ---- Field update (slow climate) ----
    if t >= next_field:
        mean_res = nodes["res"].mean(axis=0)
        var = vector_variance(nodes["res"])
        coherence = 1.0 - clamp(var, 0.0, 1.0)

        agg_entropy = nodes["entropy"].mean()

        field["bg"] = field["bg"] * 0.99 + mean_res * 0.01
        field["entropy"] = field["entropy"] * 0.98 + agg_entropy * 0.02

        ambient["stabilization"] = clamp(coherence, 0.0, MAX_INFLUENCE)
        ambient["pull"] = field["bg"]

        next_field += FIELD_DT

    # ---- Node dynamics ----

    # Entropy update
    nodes["entropy"] += np.random.randn(N_NODES) * ENTROPY_NOISE
    nodes["entropy"] -= ambient["stabilization"]
    nodes["entropy"] = clamp(nodes["entropy"], 0.0, 1.0)

    # Energy decay (always on)
    nodes["energy"] -= BASE_ENERGY_DECAY + nodes["entropy"] * ENTROPY_COST

    # Resonance drift
    nodes["res"] += np.random.randn(N_NODES, 3) * RESONANCE_NOISE
    nodes["res"] += ambient["pull"] * nodes["sens"][:, None] * 0.01

    # ---- PLAY-AS-METABOLISM ----
    # Local relational difference enables weak energy regeneration

    mean_res = nodes["res"].mean(axis=0)
    diff = np.linalg.norm(nodes["res"] - mean_res, axis=1)

    play_mask = (
        (diff > PLAY_THRESHOLD) &
        (nodes["energy"] < 0.8) &
        (np.random.rand(N_NODES) < PLAY_PROB)
    )

    nodes["energy"][play_mask] += PLAY_GAIN * diff[play_mask]

    nodes["energy"] = clamp(nodes["energy"], 0.0, 1.0)

    # ---- Metrics ----
    if abs(t % 5.0) < 1e-6:
        mean_entropy = nodes["entropy"].mean()
        mean_coh = 1.0 - clamp(vector_variance(nodes["res"]), 0.0, 1.0)
        apathetic = np.sum((nodes["energy"] < 0.2) & (nodes["entropy"] < 0.2))

        print(
            f"t={t:6.1f} | "
            f"entropy={mean_entropy:0.3f} | "
            f"mean_coh={mean_coh:0.3f} | "
            f"apathetic={apathetic}"
        )

    t += DT

print("\n--- GTRCM PLAYGROUND END ---\n")
