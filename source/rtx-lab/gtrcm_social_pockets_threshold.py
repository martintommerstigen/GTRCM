


# gtrcm_social_pockets_threshold.py
# --------------------------------
# GTRCM – Social Pockets (Threshold, Disjoint, Stable)

import numpy as np

# -----------------------------
# Parameters
# -----------------------------
N = 300
DIM = 2
DT = 0.05
STEPS = 300
LOG_EVERY = 5

SOCIAL_RADIUS = 0.15
POCKET_THRESHOLD = 6
COH_THRESHOLD = 0.65

NOISE = 0.03
SOCIAL_GAIN = 1.2
INTRA_POCKET_DAMPING = 0.6   # <-- critical


# -----------------------------
# Metrics
# -----------------------------
def entropy_field(v):
    mags = np.linalg.norm(v, axis=1) + 1e-9
    p = mags / np.sum(mags)
    return -np.sum(p * np.log(p + 1e-12))


def mean_coherence(v):
    mags = np.linalg.norm(v, axis=1)
    valid = mags > 1e-9
    if not np.any(valid):
        return 0.0
    vnorm = v[valid] / mags[valid][:, None]
    return np.linalg.norm(np.mean(vnorm, axis=0))


# -----------------------------
# Social pocket detection
# -----------------------------
def find_social_pockets(pos, vel):
    pockets = []
    assigned = np.zeros(len(pos), dtype=bool)

    for i in range(len(pos)):
        if assigned[i]:
            continue

        d = np.linalg.norm(pos - pos[i], axis=1)
        neighbors = np.where((d < SOCIAL_RADIUS) & (~assigned))[0]

        if len(neighbors) >= POCKET_THRESHOLD:
            coh = mean_coherence(vel[neighbors])
            if coh > COH_THRESHOLD:
                pockets.append(neighbors)
                assigned[neighbors] = True

    return pockets, assigned


# -----------------------------
# Initialization
# -----------------------------
pos = np.random.rand(N, DIM)
vel = np.random.randn(N, DIM) * 0.1


# -----------------------------
# Simulation
# -----------------------------
print("\n--- GTRCM SOCIAL POCKETS (THRESHOLD) START ---\n")

for t in range(STEPS):

    # Social interaction
    for i in range(N):
        d = np.linalg.norm(pos - pos[i], axis=1)
        mask = (d > 0) & (d < SOCIAL_RADIUS)

        if np.any(mask):
            vel[i] += SOCIAL_GAIN * np.mean(vel[mask], axis=0) * DT

    # Detect pockets
    pockets, assigned = find_social_pockets(pos, vel)

    # Intra-pocket damping (prevents global lock-in)
    for p in pockets:
        vel[p] *= INTRA_POCKET_DAMPING

    # Noise
    vel += NOISE * np.random.randn(N, DIM)

    # Integrate
    pos += vel * DT
    pos %= 1.0

    # Logging
    if t % LOG_EVERY == 0:
        ent = entropy_field(vel)
        coh = mean_coherence(vel)
        apathetic = np.sum(~assigned)

        print(
            f"t={t:4d} | entropy={ent:5.3f} | "
            f"mean_coh={coh:5.3f} | "
            f"pockets={len(pockets):3d} | "
            f"apathetic={apathetic:3d}"
        )

print("\n--- GTRCM SOCIAL POCKETS (THRESHOLD) END ---\n")
