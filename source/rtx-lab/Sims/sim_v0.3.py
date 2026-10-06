#!/usr/bin/env python3
"""
RTX Stress-Test Simulator
Phase 0.3 — Spatial Climate Field

Key addition:
- Weak spatial differentiation (field regions)
- No intelligence, no goals, no semantics
"""

import numpy as np

# ============================================================
# 1. GLOBAL CONSTANTS (DO NOT TOUCH LOGIC LATER)
# ============================================================

N_NODES = 1000
N_REGIONS = 8              # spatial climate patches (NEW)

SIM_TICK = 0.1
FIELD_TICK = 5.0
SIM_DURATION = 60 * 5

GLOBAL_STIFFNESS = 0.3
MAX_INFLUENCE = 0.2

BACKGROUND_LERP = 0.01
ENTROPY_LERP = 0.02

MIN_COHERENCE = 0.05
ANTI_APATHY_NOISE = 0.002

RANDOM_SEED = 42


# ============================================================
# 2. INITIALIZATION
# ============================================================

if RANDOM_SEED is not None:
    np.random.seed(RANDOM_SEED)

# --- Nodes ---
nodes = {
    "entropy": np.random.rand(N_NODES),
    "energy": np.random.rand(N_NODES),
    "res": np.random.randn(N_NODES, 3),
    "sens": np.random.rand(N_NODES),
    "region": np.random.randint(0, N_REGIONS, size=N_NODES)
}

# --- Field regions ---
regions = []
for _ in range(N_REGIONS):
    regions.append({
        "bg": np.zeros(3),
        "ambient_entropy": 0.0
    })

t = 0.0
next_field_tick = 0.0

ambient_by_region = [
    {"pull": np.zeros(3), "stabilization": 0.0, "noise": 0.0}
    for _ in range(N_REGIONS)
]


# ============================================================
# 3. RTX FIELD UPDATE (PER REGION)
# ============================================================

def update_region(region_nodes, region_state):
    entropies = region_nodes["entropy"]
    vectors = region_nodes["res"]

    if len(entropies) == 0:
        return {"pull": np.zeros(3), "stabilization": 0.0, "noise": 0.0}, 0.0, 0.0

    aggregate_entropy = entropies.mean()
    mean_res = vectors.mean(axis=0)
    variance = vectors.var(axis=0).mean()

    coherence = 1.0 - min(variance, 1.0)

    region_state["bg"] = (
        (1.0 - BACKGROUND_LERP) * region_state["bg"]
        + BACKGROUND_LERP * mean_res
    )

    region_state["ambient_entropy"] = (
        (1.0 - ENTROPY_LERP) * region_state["ambient_entropy"]
        + ENTROPY_LERP * aggregate_entropy
    )

    noise = 0.0
    if coherence < MIN_COHERENCE:
        noise = ANTI_APATHY_NOISE * (MIN_COHERENCE - coherence)

    ambient = {
        "pull": region_state["bg"],
        "stabilization": np.clip(coherence, 0.0, MAX_INFLUENCE),
        "noise": noise
    }

    return ambient, aggregate_entropy, coherence


# ============================================================
# 4. NODE TICK
# ============================================================

def node_tick(nodes, ambient_by_region):
    for r in range(N_REGIONS):
        idx = nodes["region"] == r
        if not np.any(idx):
            continue

        ambient = ambient_by_region[r]

        noise = np.random.randn(idx.sum()) * (0.01 + ambient["noise"])
        nodes["entropy"][idx] += noise - ambient["stabilization"]
        nodes["entropy"][idx] = np.clip(nodes["entropy"][idx], 0.0, 1.0)

        nodes["energy"][idx] -= 0.001 + nodes["entropy"][idx] * 0.01
        nodes["energy"][idx] = np.clip(nodes["energy"][idx], 0.0, 1.0)

        nodes["res"][idx] += np.random.randn(idx.sum(), 3) * 0.01
        nodes["res"][idx] += ambient["pull"] * nodes["sens"][idx][:, None] * 0.01


# ============================================================
# 5. METRICS
# ============================================================

def log_metrics(t, nodes, region_stats):
    global_entropy = nodes["entropy"].mean()
    apathetic = np.sum(
        (nodes["energy"] < 0.2) &
        (nodes["entropy"] < 0.2)
    )

    mean_coherence = np.mean([c for _, c in region_stats])

    print(
        f"t={t:6.1f} | "
        f"entropy={global_entropy:.3f} | "
        f"mean_coh={mean_coherence:.3f} | "
        f"apathetic={apathetic}"
    )


# ============================================================
# 6. SIMULATION LOOP
# ============================================================

print("\n--- RTX STRESS TEST START (SPATIAL CLIMATE FIELD) ---\n")

while t < SIM_DURATION:

    if t >= next_field_tick:
        region_stats = []

        for r in range(N_REGIONS):
            idx = nodes["region"] == r
            region_nodes = {
                "entropy": nodes["entropy"][idx],
                "res": nodes["res"][idx]
            }

            ambient, agg_e, coh = update_region(region_nodes, regions[r])
            ambient_by_region[r] = ambient
            region_stats.append((agg_e, coh))

        log_metrics(t, nodes, region_stats)
        next_field_tick += FIELD_TICK

    node_tick(nodes, ambient_by_region)
    t += SIM_TICK

print("\n--- RTX STRESS TEST END ---")
