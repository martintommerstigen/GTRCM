# ============================================================
# GTRCM_G_VS_SIGMA_THETA.py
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


def collect_theta(states):

    thetas = []

    for i in range(N):
        for j in range(i+1, N):
            overlap = np.vdot(states[i], states[j])
            thetas.append(np.angle(overlap))

    return np.array(thetas)

# ============================================================
# MAIN ANALYSIS
# ============================================================

all_sigmas = []
all_ratios = []

print("Running g'/g vs sigma_theta analysis...")

for noise in NOISE_VALUES:
    for align in ALIGN_VALUES:

        run_sigmas = []
        run_ratios = []

        for run in range(RUNS):

            states = np.array([random_state() for _ in range(N)])

            # thermalize
            for _ in range(THERM):
                states = evolve(states, noise, align)

            time_sigmas = []
            time_ratios = []

            for _ in range(TIME_SAMPLES):

                for _ in range(STEPS // TIME_SAMPLES):
                    states = evolve(states, noise, align)

                ratio = compute_ratio(states)
                thetas = collect_theta(states)

                sigma = np.std(thetas)

                time_sigmas.append(sigma)
                time_ratios.append(ratio)

            run_sigmas.append(np.mean(time_sigmas))
            run_ratios.append(np.mean(time_ratios))

        mean_sigma = np.mean(run_sigmas)
        mean_ratio = np.mean(run_ratios)

        all_sigmas.append(mean_sigma)
        all_ratios.append(mean_ratio)

        print(f"noise={noise:.3f}, align={align:.3f} → sigma={mean_sigma:.3f}, g'/g={mean_ratio:.4f}")

# ============================================================
# SORT (for clean curve)
# ============================================================

all_sigmas = np.array(all_sigmas)
all_ratios = np.array(all_ratios)

idx = np.argsort(all_sigmas)

all_sigmas = all_sigmas[idx]
all_ratios = all_ratios[idx]

# ============================================================
# PLOT
# ============================================================

plt.figure(figsize=(7,5))

plt.plot(all_sigmas, all_ratios, 'o-')

plt.xlabel("sigma_theta")
plt.ylabel("g'/g")

plt.title("g'/g vs sigma_theta (all data combined)")

plt.grid()

plt.show()