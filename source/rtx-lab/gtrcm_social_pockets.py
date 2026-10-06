#!/usr/bin/env python3
import numpy as np

# =========================
# GTRCM SOCIAL POCKETS
# =========================

np.random.seed(42)

# ---- PARAMETRE ----
N_AGENTS = 512
DIM = 3

DT = 0.1
STEPS = 300

BASE_RESISTANCE = 0.35
SOCIAL_RADIUS = 0.25
MEMORY_DECAY = 0.995
PATH_STRENGTH = 0.08

NOISE_SCALE = 0.15
COHESION_GAIN = 0.12
APATHY_THRESHOLD = 0.6

# ---- INIT ----
pos = np.random.uniform(-1, 1, (N_AGENTS, DIM))
vel = np.random.normal(0, 0.05, (N_AGENTS, DIM))

apathy = np.random.uniform(0.2, 0.6, N_AGENTS)
field_memory = np.zeros((N_AGENTS, DIM))

# ---- HJELPERE ----
def entropy_field(v):
    mag = np.linalg.norm(v, axis=1) + 1e-9
    p = mag / np.sum(mag)
    return -np.sum(p * np.log(p + 1e-12))

def mean_coherence(v):
    norms = np.linalg.norm(v, axis=1) + 1e-9
    vhat = v / norms[:, None]
    mean_vec = np.mean(vhat, axis=0)
    return np.linalg.norm(mean_vec)

# ---- SIM ----
print("\n--- GTRCM SOCIAL POCKETS START ---\n")

for t in range(STEPS):
    # Avstandsmatrise
    diff = pos[:, None, :] - pos[None, :, :]
    dist = np.linalg.norm(diff, axis=2)

    neighbors = dist < SOCIAL_RADIUS
    np.fill_diagonal(neighbors, False)

    # Lokal sosial koherens
    local_pull = np.zeros_like(vel)

    for i in range(N_AGENTS):
        idx = np.where(neighbors[i])[0]
        if len(idx) > 0:
            center = np.mean(pos[idx], axis=0)
            local_pull[i] = center - pos[i]

    # Normaliser sosial kraft
    pull_norm = np.linalg.norm(local_pull, axis=1) + 1e-9
    local_dir = local_pull / pull_norm[:, None]

    # Apati reduseres lokalt når sosialt felt er sterkt
    social_strength = np.clip(pull_norm, 0, 1)
    apathy -= 0.02 * social_strength
    apathy = np.clip(apathy, 0, 1)

    # Feltminne: stier som gås blir lettere
    field_memory = MEMORY_DECAY * field_memory + PATH_STRENGTH * local_dir

    # Total aksjon
    noise = NOISE_SCALE * np.random.normal(0, 1, vel.shape)
    resistance = BASE_RESISTANCE + apathy[:, None]

    vel += (
        COHESION_GAIN * local_dir
        + field_memory
        + noise
        - resistance * vel
    ) * DT

    pos += vel * DT

    # ---- LOGGING ----
    if t % 5 == 0:
        ent = entropy_field(vel)
        coh = mean_coherence(vel)
        apathetic = np.sum(apathy > APATHY_THRESHOLD)

        print(
            f"t={t:4d} | "
            f"entropy={ent:5.3f} | "
            f"mean_coh={coh:5.3f} | "
            f"apathetic={apathetic}"
        )

print("\n--- GTRCM SOCIAL POCKETS END ---\n")
