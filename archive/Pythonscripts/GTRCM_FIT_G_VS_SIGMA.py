# ============================================================
# GTRCM_FIT_G_VS_SIGMA.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

np.random.seed(42)

# ============================================================
# CONFIG (samme som før)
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
# DATA COLLECTION
# ============================================================

sigmas = []
ratios = []

print("Collecting data...")

for noise in NOISE_VALUES:
    for align in ALIGN_VALUES:

        run_sigmas = []
        run_ratios = []

        for run in range(RUNS):

            states = np.array([random_state() for _ in range(N)])

            for _ in range(THERM):
                states = evolve(states, noise, align)

            time_sigmas = []
            time_ratios = []

            for _ in range(TIME_SAMPLES):

                for _ in range(STEPS // TIME_SAMPLES):
                    states = evolve(states, noise, align)

                ratio = compute_ratio(states)
                sigma = np.std(collect_theta(states))

                time_sigmas.append(sigma)
                time_ratios.append(ratio)

            run_sigmas.append(np.mean(time_sigmas))
            run_ratios.append(np.mean(time_ratios))

        sigmas.append(np.mean(run_sigmas))
        ratios.append(np.mean(run_ratios))

sigmas = np.array(sigmas)
ratios = np.array(ratios)

# sort
idx = np.argsort(sigmas)
sigmas = sigmas[idx]
ratios = ratios[idx]

# ============================================================
# FIT FUNCTIONS
# ============================================================

def tanh_model(x, a, b, c):
    return a * np.tanh(b * x) + c

def sigmoid_model(x, a, b, c, d):
    return a / (1 + np.exp(-b * (x - c))) + d

def arctan_model(x, a, b, c):
    return a * np.arctan(b * x) + c

# ============================================================
# FITTING
# ============================================================

print("\nFitting models...")

# TANH
popt_tanh, _ = curve_fit(tanh_model, sigmas, ratios, p0=[0.5, 1.0, 0.3])
print("tanh params:", popt_tanh)

# SIGMOID
popt_sig, _ = curve_fit(sigmoid_model, sigmas, ratios, p0=[0.7, 2.0, 1.0, 0.2])
print("sigmoid params:", popt_sig)

# ARCTAN
popt_arc, _ = curve_fit(arctan_model, sigmas, ratios, p0=[0.5, 1.0, 0.3])
print("arctan params:", popt_arc)

# ============================================================
# PLOT
# ============================================================

x_fit = np.linspace(min(sigmas), max(sigmas), 300)

plt.figure(figsize=(7,5))

plt.scatter(sigmas, ratios, label="Data")

plt.plot(x_fit, tanh_model(x_fit, *popt_tanh), label="tanh fit")
plt.plot(x_fit, sigmoid_model(x_fit, *popt_sig), label="sigmoid fit")
plt.plot(x_fit, arctan_model(x_fit, *popt_arc), label="arctan fit")

plt.xlabel("sigma_theta")
plt.ylabel("g'/g")

plt.title("Fit of g'/g vs sigma_theta")

plt.legend()
plt.grid()

plt.show()