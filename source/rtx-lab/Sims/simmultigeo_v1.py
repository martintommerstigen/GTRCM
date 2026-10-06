#!/usr/bin/env python3
# GTRCM – Multiscale Geometric Field (Metric-Preserving Curvature)
# No blow-up. No memory. Geometry only.

import numpy as np

# -------------------------------
# Configuration
# -------------------------------
N_NODES = 512
DIM = 2
DT = 0.05
STEPS = 6000
REPORT_EVERY = 100

FAST_ALPHA = 0.08
SLOW_ALPHA = 0.002

NOISE_FAST = 0.06
NOISE_SLOW = 0.01

COH_RADIUS = 0.15
APATHY_THRESHOLD = 0.004

CURVATURE_THRESHOLD = 0.25
CURVATURE_GAIN = 0.15
CURVATURE_DECAY = 0.95
MAX_FIELD_NORM = 2.0

EPS = 1e-8

# -------------------------------
# Metrics
# -------------------------------
def entropy(field):
    cov = np.cov(field.T)
    cov += 1e-6 * np.eye(DIM)
    return np.log(np.linalg.det(cov) + EPS)

def mean_coherence(positions):
    d = np.linalg.norm(
        positions[:, None, :] - positions[None, :, :], axis=-1
    )
    return np.mean(d < COH_RADIUS)

def normalize(v, max_norm):
    n = np.linalg.norm(v, axis=1, keepdims=True)
    return v / np.maximum(n, max_norm)

# -------------------------------
# Init
# -------------------------------
np.random.seed()

pos = np.random.uniform(-1, 1, (N_NODES, DIM))
fast = np.zeros_like(pos)
slow = np.zeros_like(pos)
curvature = np.zeros(N_NODES)

# -------------------------------
# Simulation
# -------------------------------
print("\n--- GTRCM MULTISCALE FIELD (METRIC SAFE) START ---\n")

for step in range(STEPS):

    # Fast exploratory field
    fast += FAST_ALPHA * np.random.normal(0, NOISE_FAST, fast.shape)

    # Slow landscape bending
    slow += SLOW_ALPHA * np.tanh(fast)
    slow += np.random.normal(0, NOISE_SLOW, slow.shape)

    # Curvature estimate (directional mismatch)
    accel = fast - slow
    curvature = CURVATURE_DECAY * curvature + np.linalg.norm(accel, axis=1)

    # Curvature-triggered bending (direction only)
    active = curvature > CURVATURE_THRESHOLD
    if np.any(active):
        direction = accel[active]
        direction /= np.linalg.norm(direction, axis=1, keepdims=True) + EPS
        fast[active] += CURVATURE_GAIN * direction
        slow[active] += 0.5 * CURVATURE_GAIN * direction

    # Metric preservation
    fast = normalize(fast, MAX_FIELD_NORM)
    slow = normalize(slow, MAX_FIELD_NORM)

    # Motion
    vel = fast + slow
    pos += vel * DT
    pos = np.tanh(pos)

    # Report
    if step % REPORT_EVERY == 0:
        try:
            e = entropy(pos)
        except Exception:
            e = np.nan
        coh = mean_coherence(pos)
        apathetic = np.sum(np.linalg.norm(vel, axis=1) < APATHY_THRESHOLD)

        print(
            f"t={step*DT:6.1f} | "
            f"entropy={e:6.3f} | "
            f"mean_coh={coh:5.3f} | "
            f"apathetic={apathetic}"
        )

print("\n--- GTRCM MULTISCALE FIELD (METRIC SAFE) END ---\n")
