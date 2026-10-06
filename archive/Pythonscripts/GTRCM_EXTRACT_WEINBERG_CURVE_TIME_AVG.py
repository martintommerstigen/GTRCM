# ============================================================
# GTRCM_EXTRACT_WEINBERG_CURVE_TIME_AVG.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 50
DIM = 2

THERM = 120
STEPS = 200

RUNS = 16
TIME_SAMPLES = 20   # 🔥 critical

NOISE_TARGET = 0.02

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

        alignment_field = alignment_accum / weight_accum if weight_accum > 0 else 0.0

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)

            theta_eff = theta - EPS * align_strength * alignment_field

            total += np.exp(1j * theta_eff) * states[j]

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
# EXTRACT CURVE (TIME-AVERAGED)
# ============================================================

means = []
stds = []

print(f"Extracting TIME-AVERAGED curve at noise ≈ {NOISE_TARGET}")

for align in ALIGN_VALUES:

    run_values = []

    for run in range(RUNS):

        states = np.array([random_state() for _ in range(N)])

        for _ in range(THERM):
            states = evolve(states, NOISE_TARGET, align)

        time_series = []

        for _ in range(TIME_SAMPLES):
            for _ in range(STEPS // TIME_SAMPLES):
                states = evolve(states, NOISE_TARGET, align)

            time_series.append(compute_ratio(states))

        run_values.append(np.mean(time_series))

    run_values = np.array(run_values)

    means.append(np.mean(run_values))
    stds.append(np.std(run_values))

    print(f"align={align:.3f} → g'/g={means[-1]:.4f} ± {stds[-1]:.4f}")

means = np.array(means)
stds = np.array(stds)

# ============================================================
# PLOT
# ============================================================

plt.figure(figsize=(7,5))

plt.errorbar(
    ALIGN_VALUES,
    means,
    yerr=stds,
    marker='o',
    capsize=4
)

plt.xlabel("Mean-field alignment strength")
plt.ylabel("g'/g")

plt.title(f"Weinberg curve (time-averaged, noise={NOISE_TARGET})")

plt.grid()
plt.show()