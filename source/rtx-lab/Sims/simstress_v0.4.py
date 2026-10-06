import numpy as np

# =========================
# GLOBAL CONSTANTS
# =========================

N_NODES = 1000
N_REGIONS = 8

SIM_TICK = 0.1
FIELD_TICK = 5.0
SIM_DURATION = 300.0

GLOBAL_STIFFNESS = 0.3
MAX_INFLUENCE = 0.2

BACKGROUND_LERP = 0.01
ENTROPY_LERP = 0.02

PLAY_PROB_BASE = 0.001      # baseline chance to "wander"
PLAY_ENTROPY_WEIGHT = 0.01  # chaos encourages play
PLAY_ENERGY_WEIGHT = 0.01   # low energy encourages play

np.random.seed(42)

# =========================
# INITIAL STATE
# =========================

nodes = {
    "entropy": np.random.rand(N_NODES),
    "energy": np.random.rand(N_NODES),
    "res": np.random.randn(N_NODES, 3),
    "sens": np.random.rand(N_NODES),
    "region": np.random.randint(0, N_REGIONS, size=N_NODES)
}

field = {
    "bg": np.zeros((N_REGIONS, 3)),
    "entropy": np.zeros(N_REGIONS)
}

t = 0.0
next_field = 0.0

# =========================
# METRICS
# =========================

def coherence(vectors):
    var = vectors.var(axis=0).mean()
    return max(0.0, 1.0 - min(var, 1.0))

def apathetic_count():
    return np.sum((nodes["energy"] < 0.2) & (nodes["entropy"] < 0.2))

print("\n--- RTX STRESS TEST START (PLAYGROUND TOPOLOGY) ---\n")

# =========================
# MAIN LOOP
# =========================

while t < SIM_DURATION:

    if t >= next_field:
        for r in range(N_REGIONS):
            idx = nodes["region"] == r
            if not np.any(idx):
                continue

            mean_res = nodes["res"][idx].mean(axis=0)
            var = nodes["res"][idx].var(axis=0).mean()
            coh = max(0.0, 1.0 - min(var, 1.0))

            agg_entropy = nodes["entropy"][idx].mean()

            field["bg"][r] = field["bg"][r] * (1 - BACKGROUND_LERP) + mean_res * BACKGROUND_LERP
            field["entropy"][r] = field["entropy"][r] * (1 - ENTROPY_LERP) + agg_entropy * ENTROPY_LERP

        next_field += FIELD_TICK

    # --- NODE TICK ---
    noise = np.random.randn(N_NODES) * 0.01

    for i in range(N_NODES):
        r = nodes["region"][i]

        # Climate influence
        stab = np.clip(1.0 - field["entropy"][r], 0, MAX_INFLUENCE)
        pull = field["bg"][r]

        # Entropy / energy
        nodes["entropy"][i] += noise[i] - stab
        nodes["entropy"][i] = np.clip(nodes["entropy"][i], 0, 1)

        nodes["energy"][i] -= 0.001 + nodes["entropy"][i] * 0.01
        nodes["energy"][i] = np.clip(nodes["energy"][i], 0, 1)

        # Resonance drift
        nodes["res"][i] += np.random.randn(3) * 0.01
        nodes["res"][i] += pull * nodes["sens"][i] * 0.01

        # --- PLAY MECHANIC (TOPOLOGICAL LEK) ---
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
