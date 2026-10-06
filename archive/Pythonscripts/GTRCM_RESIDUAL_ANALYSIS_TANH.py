# ============================================================
# GTRCM_RESIDUAL_ANALYSIS_TANH.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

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
# TANH MODEL
# ============================================================

def tanh_model(x, a, b, c):
    return a * np.tanh(b * x) + c

# ============================================================
# FIT
# ============================================================

params, _ = curve_fit(tanh_model, sigmas, ratios, p0=[0.7, 1.0, 0.0])
a, b, c = params

print("\nFitted parameters:")
print(f"a = {a:.4f}, b = {b:.4f}, c = {c:.4f}")

pred = tanh_model(sigmas, a, b, c)

# ============================================================
# METRICS
# ============================================================

residuals = ratios - pred

mse = np.mean(residuals**2)
rmse = np.sqrt(mse)

ss_tot = np.sum((ratios - np.mean(ratios))**2)
ss_res = np.sum(residuals**2)

r2 = 1 - ss_res / ss_tot

print("\nFit quality:")
print(f"MSE  = {mse:.6f}")
print(f"RMSE = {rmse:.6f}")
print(f"R²   = {r2:.6f}")

# ============================================================
# PLOTS
# ============================================================

# --- Fit plot
plt.figure(figsize=(7,5))
plt.scatter(sigmas, ratios, label="Data")
plt.plot(sigmas, pred, label="Tanh fit")
plt.xlabel("sigma_theta")
plt.ylabel("g'/g")
plt.title("Fit: g'/g vs sigma_theta")
plt.legend()
plt.grid()

# --- Residuals plot
plt.figure(figsize=(7,5))
plt.scatter(sigmas, residuals)
plt.axhline(0)
plt.xlabel("sigma_theta")
plt.ylabel("Residuals")
plt.title("Residuals vs sigma_theta")
plt.grid()

plt.show()