# ============================================================
# GTRCM_COLLAPSE_TEST_R_WEIGHTED.py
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

RUNS = 10
TIME_SAMPLES = 12

NOISE_VALUES = [0.01, 0.02, 0.04, 0.08]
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
# MEASUREMENTS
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


def collect_theta_and_r(states):

    thetas = []
    rs = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            thetas.append(np.angle(overlap))
            rs.append(np.abs(overlap))

    return np.array(thetas), np.array(rs)

# ============================================================
# COLLAPSE TEST (R-WEIGHTED)
# ============================================================

plt.figure(figsize=(7,5))

print("Running r-weighted collapse test...")

for noise in NOISE_VALUES:

    x_vals = []
    y_vals = []

    print(f"\nNoise = {noise}")

    for align in ALIGN_VALUES:

        run_ratios = []
        run_sigmas = []
        run_rmeans = []

        for run in range(RUNS):

            states = np.array([random_state() for _ in range(N)])

            # thermalize
            for _ in range(THERM):
                states = evolve(states, noise, align)

            time_ratios = []
            time_sigmas = []
            time_rmeans = []

            for _ in range(TIME_SAMPLES):

                for _ in range(STEPS // TIME_SAMPLES):
                    states = evolve(states, noise, align)

                ratio = compute_ratio(states)
                thetas, rs = collect_theta_and_r(states)

                sigma = np.std(thetas)
                mean_r = np.mean(rs)

                time_ratios.append(ratio)
                time_sigmas.append(sigma)
                time_rmeans.append(mean_r)

            run_ratios.append(np.mean(time_ratios))
            run_sigmas.append(np.mean(time_sigmas))
            run_rmeans.append(np.mean(time_rmeans))

        mean_ratio = np.mean(run_ratios)
        mean_sigma = np.mean(run_sigmas)
        mean_r = np.mean(run_rmeans)

        if mean_sigma == 0:
            continue

        # 🔥 FULL SCALING
        x = align * mean_r / mean_sigma

        x_vals.append(x)
        y_vals.append(mean_ratio)

        print(f"align={align:.3f}, r={mean_r:.3f}, sigma={mean_sigma:.3f}, x={x:.3f} → g'/g={mean_ratio:.4f}")

    plt.plot(x_vals, y_vals, marker='o', label=f"noise={noise}")

# ============================================================
# PLOT
# ============================================================

plt.xlabel("alignment * <r> / sigma_theta")
plt.ylabel("g'/g")

plt.title("Collapse test: r-weighted scaling")

plt.legend()
plt.grid()

plt.show()