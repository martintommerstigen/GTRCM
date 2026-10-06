# simgeo_v6_intentional_path_carving.py
# GTRCM – Intentional Path Carving
# Active creation of new paths without global control

import numpy as np

# -----------------------------
# CONFIG
# -----------------------------
N = 512
DIM = 2
DT = 0.05
STEPS = 300

BASE_SPEED = 0.35
NOISE = 0.12

INTENT_PROB = 0.08        # chance a node expresses intent
INTENT_STRENGTH = 0.6
INTENT_DECAY = 0.015

FIELD_DECAY = 0.002
FIELD_CLIP = 4.0

np.random.seed(11)

# -----------------------------
# STATE
# -----------------------------
pos = np.random.randn(N, DIM)
vel = np.zeros((N, DIM))

field_memory = np.zeros((N, DIM))
intent_field = np.zeros((N, DIM))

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
print("\n--- GTRCM INTENTIONAL PATH CARVING START ---\n")

for t in range(STEPS):

    # base exploration
    intention = np.random.normal(0, 1, (N, DIM))
    intention /= np.linalg.norm(intention, axis=1, keepdims=True) + 1e-9

    vel = BASE_SPEED * intention
    vel += NOISE * np.random.normal(0, 1, (N, DIM))

    # -------------------------
    # INTENT EXPRESSION
    # -------------------------
    mask = np.random.rand(N) < INTENT_PROB
    if np.any(mask):
        chosen = intention[mask]
        intent_field[mask] += INTENT_STRENGTH * chosen

    # decay intent
    intent_field *= (1.0 - INTENT_DECAY)

    # integrate intent into field memory (only if coherent locally)
    field_memory += 0.02 * intent_field
    field_memory *= (1.0 - FIELD_DECAY)

    field_memory = np.clip(field_memory, -FIELD_CLIP, FIELD_CLIP)

    # geometry: field acts as cost, not force
    cost = 1.0 + np.linalg.norm(field_memory, axis=1, keepdims=True)
    vel = vel / cost

    pos += vel * DT

    ent = entropy(vel)
    coh = coherence(vel)
    apathetic = np.sum(np.linalg.norm(vel, axis=1) < 0.05)

    if t % 5 == 0:
        print(
            f"t={t:4d} | entropy={ent:6.3f} | mean_coh={coh:6.3f} | apathetic={apathetic}"
        )

print("\n--- GTRCM INTENTIONAL PATH CARVING END ---\n")
