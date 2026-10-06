# ============================================================
# RTX STRESS TEST v0.5 — HOMEOSTATIC PLAYGROUND
# ============================================================
# Invariants:
# - No goals, no rewards, no learning
# - Climate does NOT drive entropy to zero
# - Entropy is held inside a living band
# - Topological play (region hopping) is reversible
# - All dynamics emerge from physics, not intention
# ============================================================

import numpy as np

# =========================
# GLOBAL CONSTANTS
# =========================

N_NODES = 1000
N_REGIONS = 8

SIM_TICK = 0.1
FIELD_TICK = 5.0
SIM_DURATION = 300.0

GLOBAL_STIFFNESS = 0.15
MAX_INFLUENCE = 0.15

BACKGROUND_LERP = 0.01
ENTROPY_LERP = 0.02

# --- Homeostasis ---
BASE_ENTROPY = 0.35
ENTROPY_BANDWIDTH = 0.15
HOMEOSTATIC_GAIN = 0.05

# --- Play (topological wandering) ---
PLAY_PROB_BASE = 0.001
PLAY_ENTROPY_WEIGHT = 0.01
PLAY_ENERGY_WEIGHT = 0.01

np.random.seed(42)

# =========================
# INITIAL STATE
# =========================

nodes = {
    "entropy": np.clip(np.random.rand(N_NODES), 0, 1),
    "energy": np.clip(np.random.rand(N_NODES), 0, 1),
    "res": np.random.randn(N_NODES, 3),
    "sens": np.random.rand(N_NODES),
    "region": np.random.randint(0, N_REGIONS, size=N_NODES)
}

field = {
    "bg": np.zeros((N_REGIONS, 3)),
    "entropy": np.ones(N_REGIONS) * BASE_ENTROPY
}

t = 0.0
next_field = 0.0

# =========================
# METRICS
# =========================

def coherence(vectors):
    if len(vectors) < 2:
        return 0.0
    var = vectors.var(axis=0).mean()
    return max(0.0, 1.0 - min(var, 1.0))

def apathetic_count():
    return np.sum((nodes["energy"] < 0.2) & (nodes["entropy"] < 0.2))

print("\n--- RTX STRESS TEST START (HOMEOSTATIC PLAYGROUND) ---\n")

# =========================
# MAIN LOOP
# =========================

while t < SIM_DURATION:

    # --- SLOW FIELD UPDATE ---
    if t >= next_field:
        for r in range(N_REGIONS):
            idx = nodes["region"] == r
            if not np.any(idx):
                continue

            mean_res = nodes["res"][idx].mean(axis=0)
            agg_entropy = nodes["entropy"][idx].mean()

            field["bg"][r] = (
                field["bg"][r] * (1 - BACKGROUND_LERP)
                + mean_res * BACKGROUND_LERP
            )

            field["entropy"][r] = (
                field["entropy"][r] * (1 - ENTROPY_LERP)
                + agg_entropy * ENTROPY_LERP
            )

        next_field += FIELD_TICK

    # --- NODE TICK ---
    noise = np.random.randn(N_NODES) * 0.01

    for i in range(N_NODES):
        r = nodes["region"][i]

        # --- Homeostatic entropy target ---
        local_shift = (field["entropy"][r] - BASE_ENTROPY) * 0.5
        target_entropy = np.clip(
            BASE_ENTROPY + local_shift,
            BASE_ENTROPY - ENTROPY_BANDWIDTH,
            BASE_ENTROPY + ENTROPY_BANDWIDTH
        )

        # --- Entropy dynamics (never to zero) ---
        nodes["entropy"][i] += (
            noise[i]
            + (target_entropy - nodes["entropy"][i]) * HOMEOSTATIC_GAIN
        )
        nodes["entropy"][i] = np.clip(nodes["entropy"][i], 0, 1)

        # --- Energy drain ---
        nodes["energy"][i] -= 0.001 + nodes["entropy"][i] * 0.008
        nodes["energy"][i] = np.clip(nodes["energy"][i], 0, 1)

        # --- Resonance drift ---
        nodes["res"][i] += np.random.randn(3) * 0.01
        nodes["res"][i] += field["bg"][r] * nodes["sens"][i] * 0.01

        # --- PLAY: topological wandering ---
        play_p = (
            PLAY_PROB_BASE
            + nodes["entropy"][i] * PLAY_ENTROPY_WEIGHT
            + (1.0 - nodes["energy"][i]) * PLAY_ENERGY_WEIGHT
        )

        if np.random.rand() < play_p:
            nodes["region"][i] = np.random.randint(0, N_REGIONS)

    # --- LOGGING ---
    if int(t) % 5 == 0:
        mean_entropy = nodes["entropy"].mean()
        mean_coh = np.mean([
            coherence(nodes["res"][nodes["region"] == r])
            for r in range(N_REGIONS)
            if np.any(nodes["region"] == r)
        ])
        print(
            f"t={t:6.1f} | entropy={mean_entropy:.3f} "
            f"| mean_coh={mean_coh:.3f} | apathetic={apathetic_count()}"
        )

    t += SIM_TICK

print("\n--- RTX STRESS TEST END ---\n")
