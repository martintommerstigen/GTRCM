#!/usr/bin/env python3
# GTRCM – Multiscale Geometric Field
# Geometry only. No memory. No symbols.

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
FAST_ALPHA = 0.12     # fast playful deformation
SLOW_ALPHA = 0.002    # slow landscape deformation

NOISE_FAST = 0.08
NOISE_SLOW = 0.01

COH_RADIUS = 0.15
APATHY_THRESHOLD = 0.005

# -------------------------------
# Utility
# -------------------------------
def entropy(field):
    # Differential entropy proxy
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

# Node positions
pos = np.random.uniform(-1, 1, (N_NODES, DIM))

# Velocity
vel = np.zeros_like(pos)

# Fields
slow_field = np.zeros((N_NODES, DIM))
fast_field = np.zeros((N_NODES, DIM))

# -------------------------------
# Simulation
# -------------------------------
print("\n--- GTRCM MULTISCALE FIELD START ---\n")

for step in range(STEPS):

    # ---------- Fast field (play) ----------
    noise_fast = np.random.normal(0, NOISE_FAST, (N_NODES, DIM))
    fast_field += FAST_ALPHA * noise_fast

    # ---------- Slow field (landscape) ----------
    slow_grad = np.tanh(fast_field) * SLOW_ALPHA
    slow_field += slow_grad
    slow_field += np.random.normal(0, NOISE_SLOW, (N_NODES, DIM))

    # ---------- Geometry-driven motion ----------
    vel = fast_field + slow_field
    pos += vel * DT

    # Keep bounded (topology, not walls)
    pos = np.tanh(pos)

    # ---------- Metrics ----------
    if step % REPORT_EVERY == 0:
        e = entropy(pos)
        coh = mean_coherence(pos)
        apathetic = np.sum(np.linalg.norm(vel, axis=1) < APATHY_THRESHOLD)

        print(
            f"t={step*DT:6.1f} | "
            f"entropy={e:5.3f} | "
            f"mean_coh={coh:5.3f} | "
            f"apathetic={apathetic}"
        )

print("\n--- GTRCM MULTISCALE FIELD END ---\n")
