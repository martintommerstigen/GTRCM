
#!/usr/bin/env python3
# GTRCM – Multiscale Geometric Field with Curvature Threshold
# Geometry only. Events emerge from curvature.

import numpy as np

# -------------------------------
# Configuration
# -------------------------------
N_NODES = 512
DIM = 2
DT = 0.05
STEPS = 6000
REPORT_EVERY = 100

# Scales
FAST_ALPHA = 0.10
SLOW_ALPHA = 0.002

NOISE_FAST = 0.07
NOISE_SLOW = 0.01

COH_RADIUS = 0.15
APATHY_THRESHOLD = 0.005

# Curvature dynamics
CURVATURE_THRESHOLD = 0.35
CURVATURE_GAIN = 0.6
CURVATURE_DECAY = 0.92

# -------------------------------
# Utility
# -------------------------------
def entropy(field):
    cov = np.cov(field.T)
    det = np.linalg.det(cov + 1e-6 * np.eye(DIM))
    return np.log(det + 1e-9)

def mean_coherence(positions):
    dists = np.linalg.norm(
        positions[:, None, :] - positions[None, :, :], axis=-1
    )
    local = dists < COH_RADIUS
    return np.mean(local)

# -------------------------------
# Initialize
# -------------------------------
np.random.seed()

pos = np.random.uniform(-1, 1, (N_NODES, DIM))
vel = np.zeros_like(pos)

fast_field = np.zeros((N_NODES, DIM))
slow_field = np.zeros((N_NODES, DIM))
curvature = np.zeros(N_NODES)

# -------------------------------
# Simulation
# -------------------------------
print("\n--- GTRCM MULTISCALE FIELD (CURVATURE) START ---\n")

for step in range(STEPS):

    # ---------- Fast field (play) ----------
    noise_fast = np.random.normal(0, NOISE_FAST, (N_NODES, DIM))
    fast_field += FAST_ALPHA * noise_fast

    # ---------- Slow field (landscape) ----------
    slow_grad = np.tanh(fast_field) * SLOW_ALPHA
    slow_field += slow_grad
    slow_field += np.random.normal(0, NOISE_SLOW, (N_NODES, DIM))

    # ---------- Curvature estimation ----------
    accel = fast_field - slow_field
    curvature = CURVATURE_DECAY * curvature + np.linalg.norm(accel, axis=1)

    # ---------- Curvature-triggered events ----------
    active = curvature > CURVATURE_THRESHOLD
    if np.any(active):
        boost = CURVATURE_GAIN * (curvature[active][:, None])
        fast_field[active] += boost * np.sign(fast_field[active])
        slow_field[active] += 0.3 * boost

    # ---------- Geometry-driven motion ----------
    vel = fast_field + slow_field
    pos += vel * DT
    pos = np.tanh(pos)

    # ---------- Metrics ----------
    if step % REPORT_EVERY == 0:
        e = entropy(pos)
        coh = mean_coherence(pos)
        apathetic = np.sum(np.linalg.norm(vel, axis=1) < APATHY_THRESHOLD)

        print(
            f"t={step*DT:6.1f} | "
            f"entropy={e:6.3f} | "
            f"mean_coh={coh:5.3f} | "
            f"apathetic={apathetic}"
        )

print("\n--- GTRCM MULTISCALE FIELD (CURVATURE) END ---\n")
