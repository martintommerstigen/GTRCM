# ============================================================
# GTRCM_EXTRACT_WEINBERG_CURVE.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG (same as converged run)
# ============================================================

N = 50
DIM = 2

STEPS = 200
THERM = 120
RUNS = 24

NOISE_TARGET = 0.02   # 🔥 choose slice here

ALIGN_VALUES = np.linspace(0.0, 1.0, 12)

EPS = 0.05

# ============================================================
# INIT
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

# ============================================================
# EVOLUTION
# ============================================================

def evolve(states, noise, align_strength):

    new_states = np.zeros_like(states, dtype=complex)

    for i in range(N):

        total = np.zeros(DIM, dtype=complex)

        alignment_accum = 0.0
        weight_accum = 0.0

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)
            r = np.abs(overlap)

            alignment_accum += r * np.sin(theta)
            weight_accum += r

        if weight_accum > 0:
            alignment_field = alignment_accum / weight_accum
        else:
            alignment_field = 0.0

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)

            theta_eff = theta - EPS * align_strength * alignment_field

            phase = np.exp(1j * theta_eff)

            total += phase * states[j]

        total += noise * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states

# ============================================================
# COUPLING
# ============================================================

def compute_ratio(states):

    num = 0.0
    den = 0.0
    count = 0

    for i in range(N):
        for j in range(i+1, N):

            overlap = np.vdot(states[i], states[j])

            r = np.abs(overlap)
            theta = np.angle(overlap)

            num += np.abs(r * np.sin(theta))
            den += np.abs(r * np.cos(theta))
            count += 1

    return (num / count) / (den / count)

# ============================================================
# EXTRACT CURVE
# ============================================================

ratios_mean = []
ratios_std = []

print(f"Extracting curve at noise ≈ {NOISE_TARGET}")

for align in ALIGN_VALUES:

    ratios = []

    for run in range(RUNS):

        states = np.array([random_state() for _ in range(N)])

        for _ in range(THERM):
            states = evolve(states, NOISE_TARGET, align)

        for _ in range(STEPS):
            states = evolve(states, NOISE_TARGET, align)

        ratios.append(compute_ratio(states))

    ratios = np.array(ratios)

    ratios_mean.append(np.mean(ratios))
    ratios_std.append(np.std(ratios))

    print(f"align={align:.3f} → g'/g={np.mean(ratios):.4f} ± {np.std(ratios):.4f}")

ratios_mean = np.array(ratios_mean)
ratios_std = np.array(ratios_std)

# ============================================================
# PLOT (WEINBERG CURVE)
# ============================================================

plt.figure(figsize=(7,5))

plt.errorbar(
    ALIGN_VALUES,
    ratios_mean,
    yerr=ratios_std,
    marker='o',
    capsize=4
)

plt.xlabel("Mean-field alignment strength")
plt.ylabel("g'/g")

plt.title(f"Weinberg-like curve (noise ≈ {NOISE_TARGET})")

plt.grid()

plt.show()