
#!/usr/bin/env python3
"""
RTX Stress-Test Simulator
Phase 0.1 — Climate Observation with Anti-Apati Physics

Invariant goals:
- No intelligence
- No goals
- No optimization
- Only field physics
"""

import numpy as np

# ============================================================
# 1. GLOBAL CONSTANTS (DO NOT TOUCH LOGIC LATER)
# ============================================================

N_NODES = 1000

SIM_TICK = 0.1            # fast node tick
FIELD_TICK = 5.0          # slow RTX tick
SIM_DURATION = 60 * 5     # 5 minutes simulated time

GLOBAL_STIFFNESS = 0.3
MAX_INFLUENCE = 0.2

BACKGROUND_LERP = 0.01
ENTROPY_LERP = 0.02

# --- Anti-apati parameters (NEW, minimal) ---
MIN_COHERENCE = 0.05      # below this, field is "too dead"
ANTI_APATHY_NOISE = 0.003 # very small, global, unbiased

RANDOM_SEED = 42          # set None for nondeterministic runs


# ============================================================
# 2. INITIALIZATION
# ============================================================

if RANDOM_SEED is not None:
    np.random.seed(RANDOM_SEED)

nodes = {
    "entropy": np.random.rand(N_NODES),
    "energy": np.random.rand(N_NODES),
    "res": np.random.randn(N_NODES, 3),
    "sens": np.random.rand(N_NODES)
}

field = {
    "bg": np.zeros(3),
    "ambient_entropy": 0.0
}

t = 0.0
next_field_tick = 0.0

ambient = {
    "stabilization": 0.0,
    "pull": np.zeros(3),
    "pressure": 0.0,
    "noise": 0.0
}


# ============================================================
# 3. RTX FIELD UPDATE (SLOW, STATISTICAL)
# ============================================================

def update_field(nodes, field_state):
    entropies = nodes["entropy"]
    vectors = nodes["res"]

    aggregate_entropy = entropies.mean()

    mean_resonance = vectors.mean(axis=0)
    variance = vectors.var(axis=0).mean()

    coherence = 1.0 - min(variance, 1.0)

    field_pressure = (
        aggregate_entropy * GLOBAL_STIFFNESS
        - coherence
    )
    field_pressure = np.clip(field_pressure, -MAX_INFLUENCE, MAX_INFLUENCE)

    # --- Climate drift (very slow) ---
    field_state["bg"] = (
        (1.0 - BACKGROUND_LERP) * field_state["bg"]
        + BACKGROUND_LERP * mean_resonance
    )

    field_state["ambient_entropy"] = (
        (1.0 - ENTROPY_LERP) * field_state["ambient_entropy"]
        + ENTROPY_LERP * aggregate_entropy
    )

    # --- Anti-apati: only if field is too quiet ---
    noise_level = 0.0
    if coherence < MIN_COHERENCE:
        noise_level = ANTI_APATHY_NOISE * (MIN_COHERENCE - coherence)

    ambient = {
        "pull": field_state["bg"],
        "stabilization": np.clip(coherence, 0.0, MAX_INFLUENCE),
        "pressure": field_pressure,
        "noise": noise_level
    }

    return ambient, aggregate_entropy, coherence


# ============================================================
# 4. NODE TICK (LOCAL PHYSICS ONLY)
# ============================================================

def node_tick(nodes, ambient):
    # --- Entropy evolution ---
    noise = np.random.randn(N_NODES) * (0.01 + ambient["noise"])
    nodes["entropy"] += noise - ambient["stabilization"]
    nodes["entropy"] = np.clip(nodes["entropy"], 0.0, 1.0)

    # --- Energy drain ---
    nodes["energy"] -= 0.001 + nodes["entropy"] * 0.01
    nodes["energy"] = np.clip(nodes["energy"], 0.0, 1.0)

    # --- Resonance drift ---
    nodes["res"] += np.random.randn(N_NODES, 3) * 0.01
    nodes["res"] += ambient["pull"] * nodes["sens"][:, None] * 0.01


# ============================================================
# 5. METRICS (OBSERVATION ONLY)
# ============================================================

def log_metrics(t, nodes, agg_entropy, coherence, ambient):
    apathetic = np.sum(
        (nodes["energy"] < 0.2) &
        (nodes["entropy"] < 0.2)
    )

    print(
        f"t={t:6.1f} | "
        f"entropy={agg_entropy:.3f} | "
        f"coherence={coherence:.3f} | "
        f"apathetic={apathetic} | "
        f"field_noise={ambient['noise']:.4f}"
    )


# ============================================================
# 6. SIMULATION LOOP
# ============================================================

print("\n--- RTX STRESS TEST START (ANTI-APATHY FIELD) ---\n")

while t < SIM_DURATION:

    if t >= next_field_tick:
        ambient, agg_entropy, coherence = update_field(nodes, field)
        log_metrics(t, nodes, agg_entropy, coherence, ambient)
        next_field_tick += FIELD_TICK

    node_tick(nodes, ambient)
    t += SIM_TICK

print("\n--- RTX STRESS TEST END ---")
