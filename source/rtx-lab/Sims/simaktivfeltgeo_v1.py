
# simgeo_v4_active_field_memory.py
# GTRCM – Active (Constructive) Field Memory
# Geometry-first, metric-safe, non-agentic field memory

import numpy as np

# -----------------------------
# CONFIG
# -----------------------------
N = 512                 # number of agents
DIM = 2                 # spatial dimensions
DT = 0.05
STEPS = 300
WORLD_SCALE = 10.0

# field memory parameters
MEMORY_RATE = 0.015     # how fast paths are written
DECAY_RATE = 0.001      # how fast unused paths fade
MEMORY_CLIP = 3.0       # metric safety bound

# motion parameters
BASE_SPEED = 0.35
NOISE = 0.15

np.random.seed(42)

# -----------------------------
# INITIAL STATE
# -----------------------------
pos = np.random.uniform(-WORLD_SCALE, WORLD_SCALE, (N, DIM))
vel = np.zeros((N, DIM))

# field memory is a spatial tensor (metric modifier)
# here represented as a vector field that alters cost
field_memory = np.zeros((N, DIM))

# -----------------------------
# HELPERS
# -----------------------------
def entropy(v):
    mag = np.linalg.norm(v, axis=1) + 1e-9
    p = mag / np.sum(mag)
    return -np.sum(p * np.log(p + 1e-9))

def coherence(v):
    m = np.mean(v, axis=0)
    return np.linalg.norm(m)

# -----------------------------
# MAIN LOOP
# -----------------------------
print("\n--- GTRCM ACTIVE FIELD MEMORY START ---\n")

for t in range(STEPS):

    # ---- intentional direction (agent choice, not field-driven)
    intention = np.random.normal(0, 1, (N, DIM))
    intention /= np.linalg.norm(intention, axis=1, keepdims=True) + 1e-9

    # ---- movement with noise
    vel = BASE_SPEED * intention
    vel += NOISE * np.random.normal(0, 1, (N, DIM))

    # ---- field memory reacts (writes trails)
    field_memory += MEMORY_RATE * vel

    # ---- decay (paths fade if unused)
    field_memory *= (1.0 - DECAY_RATE)

    # ---- metric safety
    field_memory = np.clip(field_memory, -MEMORY_CLIP, MEMORY_CLIP)

    # ---- apply geometric influence (cost shaping, not force)
    # movement is NOT pushed – only damped/amplified
    vel = vel / (1.0 + np.linalg.norm(field_memory, axis=1, keepdims=True))

    # ---- update positions
    pos += vel * DT

    # ---- diagnostics
    ent = entropy(vel)
    coh = coherence(vel)
    apathetic = np.sum(np.linalg.norm(vel, axis=1) < 0.05)

    if t % 5 == 0:
        print(
            f"t={t:4d} | entropy={ent:6.3f} | mean_coh={coh:6.3f} | apathetic={apathetic}"
        )

print("\n--- GTRCM ACTIVE FIELD MEMORY END ---\n")
