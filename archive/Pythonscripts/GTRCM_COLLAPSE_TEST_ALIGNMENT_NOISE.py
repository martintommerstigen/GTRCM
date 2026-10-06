# ============================================================
# GTRCM_COLLAPSE_TEST_ALIGNMENT_NOISE.py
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

RUNS = 12
TIME_SAMPLES = 15

NOISE_VALUES = [0.01, 0.02, 0.04, 0.08]   # 🔥 multiple slices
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
# COLLAPSE TEST
# ============================================================

plt.figure(figsize=(7,5))

print("Running collapse test...")

for noise in NOISE_VALUES:

    x_vals = []
    y_vals = []

    print(f"\nNoise = {noise}")

    for align in ALIGN_VALUES:

        if noise == 0:
            continue

        run_values = []

        for run in range(RUNS):

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            time_series = []

            for _ in range(TIME_SAMPLES):
                for _ in range(STEPS // TIME_SAMPLES):
                    states = evolve(states, noise, align)

                time_series.append(compute_ratio(states))

            run_values.append(np.mean(time_series))

        mean_val = np.mean(run_values)

        x = align / noise   # 🔥 KEY SCALING

        x_vals.append(x)
        y_vals.append(mean_val)

        print(f"align={align:.3f}, x={x:.3f} → g'/g={mean_val:.4f}")

    plt.plot(x_vals, y_vals, marker='o', label=f"noise={noise}")

# ============================================================
# PLOT
# ============================================================

plt.xlabel("alignment / noise")
plt.ylabel("g'/g")

plt.title("Collapse test: g'/g vs (alignment / noise)")

plt.legend()
plt.grid()

plt.show()