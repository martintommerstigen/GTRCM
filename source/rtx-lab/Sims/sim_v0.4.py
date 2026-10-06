
#!/usr/bin/env python3
"""
RTX Stress-Test Simulator
Phase 0.4 — Diffusive Spatial Climate Field

New:
- Passive inter-region diffusion
- No goals, no correction, no intelligence
"""

import numpy as np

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

# NEW
DIFFUSION_RATE = 0.02      # extremely slow
DIFFUSION_INTERVAL = 10.0 # seconds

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
    "sens": np.random.rand(N_NODES),
    "region": np.random.randint(0, N_REGIONS, size=N_NODES)
}

regions = []
for _ in range(N_REGIONS):
    regions.append({
        "bg": np.zeros(3),
        "ambient_entropy": 0.0
    })

ambient_by_region = [
    {"pull": np.zeros(3), "stabilization": 0.0, "noise": 0.0}
    for _ in range(N_REGIONS)
]

t = 0.0
next_field_tick = 0.0
next_diffusion = 0.0

# ============================================================
# 3. FIELD UPDATE (PER REGION)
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
# 4. DIFFUSION (PASSIVE)
# ============================================================

def diffuse_regions(regions):
    for i in range(len(regions)):
        j = (i + 1) % len(regions)

        delta = regions[j]["bg"] - regions[i]["bg"]
        transfer = delta * DIFFUSION_RATE

        regions[i]["bg"] += transfer
        regions[j]["bg"] -= transfer

# ============================================================
# 5. NODE TICK
# ============================================================

def node_tick(nodes, ambient):
    for r in range(N_REGIONS):
        idx = nodes["region"] == r
        if not np.any(idx):
            continue

        a = ambient[r]

        noise = np.random.randn(idx.sum()) * (0.01 + a["noise"])
        nodes["entropy"][idx] += noise - a["stabilization"]
        nodes["entropy"][idx] = np.clip(nodes["entropy"][idx], 0, 1)

        nodes["energy"][idx] -= 0.001 + nodes["entropy"][idx] * 0.01
        nodes["energy"][idx] = np.clip(nodes["energy"][idx], 0, 1)

        nodes["res"][idx] += np.random.randn(idx.sum(), 3) * 0.01
        nodes["res"][idx] += a["pull"] * nodes["sens"][idx][:, None] * 0.01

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

print("\n--- RTX STRESS TEST START (DIFFUSIVE CLIMATE FIELD) ---\n")

while t < SIM_DURATION:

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

    node_tick(nodes, ambient_by_region)
    t += SIM_TICK

print("\n--- RTX STRESS TEST END ---")
