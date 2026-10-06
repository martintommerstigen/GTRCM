#!/usr/bin/env python3
"""
RTX Stress-Test Simulator
Phase 0.6 — Seasonal Climate Field

New:
- Ultra-slow global seasonal bias
- No control, no feedback, no optimization
- Breaks closed energy loops
"""

import numpy as np
import math

# ============================================================
# 1. GLOBAL CONSTANTS
# ============================================================

N_NODES = 1000
N_REGIONS = 8

SIM_TICK = 0.1
FIELD_TICK = 5.0
SIM_DURATION = 60 * 5

GLOBAL_STIFFNESS = 0.3
MAX_INFLUENCE = 0.2

BACKGROUND_LERP = 0.01
ENTROPY_LERP = 0.02

MIN_COHERENCE = 0.05
ANTI_APATHY_NOISE = 0.002

DIFFUSION_RATE = 0.02
DIFFUSION_INTERVAL = 10.0

BASE_METABOLIC_COST = 0.001
ENTROPY_COST_FACTOR = 0.01
DIVERSITY_PROTECTION = 0.5

# NEW — SEASONAL PARAMETERS
SEASON_PERIOD = 600.0        # seconds (10 min full cycle)
SEASON_AMPLITUDE = 0.15      # very weak
SEASON_VECTOR = np.array([0.7, -0.4, 0.2])  # arbitrary, fixed

RANDOM_SEED = 42

# ============================================================
# 2. INITIALIZATION
# ============================================================

if RANDOM_SEED is not None:
    np.random.seed(RANDOM_SEED)

nodes = {
    "entropy": np.random.rand(N_NODES),
    "energy": np.random.rand(N_NODES),
    "res": np.random.randn(N_NODES, 3),
    "prev_res": np.zeros((N_NODES, 3)),
    "sens": np.random.rand(N_NODES),
    "region": np.random.randint(0, N_REGIONS, size=N_NODES)
}

regions = [
    {"bg": np.zeros(3), "ambient_entropy": 0.0}
    for _ in range(N_REGIONS)
]

ambient_by_region = [
    {"pull": np.zeros(3), "stabilization": 0.0, "noise": 0.0}
    for _ in range(N_REGIONS)
]

t = 0.0
next_field_tick = 0.0
next_diffusion = 0.0

# ============================================================
# 3. FIELD UPDATE
# ============================================================

def update_region(entropy, vectors, state):
    if len(entropy) == 0:
        return {"pull": np.zeros(3), "stabilization": 0.0, "noise": 0.0}, 0.0, 0.0

    agg_entropy = entropy.mean()
    mean_res = vectors.mean(axis=0)
    var = np.linalg.norm(vectors.var(axis=0))
    coherence = max(0.0, 1.0 - min(var, 1.0))

    state["bg"] = (1 - BACKGROUND_LERP) * state["bg"] + BACKGROUND_LERP * mean_res
    state["ambient_entropy"] = (
        (1 - ENTROPY_LERP) * state["ambient_entropy"]
        + ENTROPY_LERP * agg_entropy
    )

    noise = 0.0
    if coherence < MIN_COHERENCE:
        noise = ANTI_APATHY_NOISE * (MIN_COHERENCE - coherence)

    ambient = {
        "pull": state["bg"],
        "stabilization": min(coherence, MAX_INFLUENCE),
        "noise": noise
    }

    return ambient, agg_entropy, coherence

# ============================================================
# 4. DIFFUSION
# ============================================================

def diffuse_regions(regions):
    for i in range(len(regions)):
        j = (i + 1) % len(regions)
        delta = regions[j]["bg"] - regions[i]["bg"]
        transfer = delta * DIFFUSION_RATE
        regions[i]["bg"] += transfer
        regions[j]["bg"] -= transfer

# ============================================================
# 5. NODE TICK (SEASONAL METABOLISM)
# ============================================================

def node_tick(nodes, ambient, season_vec):
    for r in range(N_REGIONS):
        idx = nodes["region"] == r
        if not np.any(idx):
            continue

        a = ambient[r]

        # entropy
        noise = np.random.randn(idx.sum()) * (0.01 + a["noise"])
        nodes["entropy"][idx] += noise - a["stabilization"]
        nodes["entropy"][idx] = np.clip(nodes["entropy"][idx], 0, 1)

        # resonance drift
        drift = np.random.randn(idx.sum(), 3) * 0.01
        nodes["res"][idx] += drift
        nodes["res"][idx] += a["pull"] * nodes["sens"][idx][:, None] * 0.01
        nodes["res"][idx] += season_vec * 0.002  # seasonal bias

        # diversity
        delta = nodes["res"][idx] - nodes["prev_res"][idx]
        diversity = np.linalg.norm(delta, axis=1)
        diversity_factor = np.clip(diversity, 0.0, 1.0)

        # energy
        cost = BASE_METABOLIC_COST + nodes["entropy"][idx] * ENTROPY_COST_FACTOR
        protection = 1.0 - DIVERSITY_PROTECTION * diversity_factor
        nodes["energy"][idx] -= cost * protection
        nodes["energy"][idx] = np.clip(nodes["energy"][idx], 0, 1)

        nodes["prev_res"][idx] = nodes["res"][idx]

# ============================================================
# 6. METRICS
# ============================================================

def log_metrics(t, nodes, stats):
    entropy = nodes["entropy"].mean()
    apathetic = np.sum((nodes["energy"] < 0.2) & (nodes["entropy"] < 0.2))
    mean_coh = np.mean([c for _, c in stats])

    print(
        f"t={t:6.1f} | "
        f"entropy={entropy:.3f} | "
        f"mean_coh={mean_coh:.3f} | "
        f"apathetic={apathetic}"
    )

# ============================================================
# 7. SIMULATION LOOP
# ============================================================

print("\n--- RTX STRESS TEST START (SEASONAL CLIMATE FIELD) ---\n")

while t < SIM_DURATION:

    season_phase = math.sin(2 * math.pi * t / SEASON_PERIOD)
    season_vec = SEASON_VECTOR * SEASON_AMPLITUDE * season_phase

    if t >= next_field_tick:
        stats = []
        for r in range(N_REGIONS):
            idx = nodes["region"] == r
            ambient, e, c = update_region(
                nodes["entropy"][idx],
                nodes["res"][idx],
                regions[r]
            )
            ambient_by_region[r] = ambient
            stats.append((e, c))

        log_metrics(t, nodes, stats)
        next_field_tick += FIELD_TICK

    if t >= next_diffusion:
        diffuse_regions(regions)
        next_diffusion += DIFFUSION_INTERVAL

    node_tick(nodes, ambient_by_region, season_vec)
    t += SIM_TICK

print("\n--- RTX STRESS TEST END ---")
