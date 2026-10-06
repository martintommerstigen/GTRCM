# simgeo_v5_hierarchical_field_memory.py
# GTRCM – Hierarchical Active Field Memory
# Micro / Meso / Macro geometric memory layers

import numpy as np

# -----------------------------
# CONFIG
# -----------------------------
N = 512
DIM = 2
DT = 0.05
STEPS = 300
WORLD_SCALE = 10.0

BASE_SPEED = 0.35
NOISE = 0.15

# memory layers
MICRO_RATE = 0.03
MESO_RATE  = 0.01
MACRO_RATE = 0.002

MICRO_DECAY = 0.02
MESO_DECAY  = 0.005
MACRO_DECAY = 0.0005

CLIP = 3.0

np.random.seed(7)

# -----------------------------
# STATE
# -----------------------------
pos = np.random.uniform(-WORLD_SCALE, WORLD_SCALE, (N, DIM))
vel = np.zeros((N, DIM))

micro = np.zeros((N, DIM))
meso  = np.zeros((N, DIM))
macro = np.zeros((N, DIM))

# -----------------------------
# METRICS
# -----------------------------
def entropy(v):
    mag = np.linalg.norm(v, axis=1) + 1e-9
    p = mag / np.sum(mag)
    return -np.sum(p * np.log(p + 1e-9))

def coherence(v):
    return np.linalg.norm(np.mean(v, axis=0))

# -----------------------------
# LOOP
# -----------------------------
print("\n--- GTRCM HIERARCHICAL FIELD MEMORY START ---\n")

for t in range(STEPS):

    # ---- intention (agent-local, not field-driven)
    intention = np.random.normal(0, 1, (N, DIM))
    intention /= np.linalg.norm(intention, axis=1, keepdims=True) + 1e-9

    vel = BASE_SPEED * intention
    vel += NOISE * np.random.normal(0, 1, (N, DIM))

    # ---- write memory
    micro += MICRO_RATE * vel
    meso  += MESO_RATE  * micro
    macro += MACRO_RATE * meso

    # ---- decay
    micro *= (1.0 - MICRO_DECAY)
    meso  *= (1.0 - MESO_DECAY)
    macro *= (1.0 - MACRO_DECAY)

    # ---- combine as geometric cost (not force)
    field = micro + meso + macro
    field = np.clip(field, -CLIP, CLIP)

    vel = vel / (1.0 + np.linalg.norm(field, axis=1, keepdims=True))

    pos += vel * DT

    ent = entropy(vel)
    coh = coherence(vel)
    apathetic = np.sum(np.linalg.norm(vel, axis=1) < 0.05)

    if t % 5 == 0:
        print(
            f"t={t:4d} | entropy={ent:6.3f} | mean_coh={coh:6.3f} | apathetic={apathetic}"
        )

print("\n--- GTRCM HIERARCHICAL FIELD MEMORY END ---\n")
