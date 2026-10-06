# ============================================================
# GTRCM_PARAMETER_SWEEP_MEANFIELD_ALIGNMENT_WEAK_CONVERGED.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG (INCREASED SAMPLING FOR CONVERGENCE)
# ============================================================

N = 50
DIM = 2

STEPS = 200      # 🔥 increased
THERM = 120      # 🔥 increased
RUNS = 24        # 🔥 increased

NOISE_VALUES = np.linspace(0.0, 0.1, 12)
ALIGN_VALUES = np.linspace(0.0, 1.0, 12)

# 🔥 weak alignment scale (kept)
EPS = 0.05

# ============================================================
# INIT
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

# ============================================================
# EVOLUTION (MEAN-FIELD ALIGNMENT - WEAK)
# ============================================================

def evolve(states, noise, align_strength):

    new_states = np.zeros_like(states, dtype=complex)

    for i in range(N):

        total = np.zeros(DIM, dtype=complex)

        # ----------------------------------------------------
        # STEP 1: compute mean-field alignment for node i
        # ----------------------------------------------------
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

        # ----------------------------------------------------
        # STEP 2: transport with WEAK adjusted phase
        # ----------------------------------------------------
        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            theta = np.angle(overlap)

            theta_eff = theta - EPS * align_strength * alignment_field

            phase = np.exp(1j * theta_eff)

            total += phase * states[j]

        # ----------------------------------------------------
        # STEP 3: noise
        # ----------------------------------------------------
        total += noise * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        new_states[i] = total

    # normalize
    for i in range(N):
        new_states[i] /= np.linalg.norm(new_states[i])

    return new_states

# ============================================================
# COUPLING MEASURE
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
# SWEEP
# ============================================================

results = np.zeros((len(NOISE_VALUES), len(ALIGN_VALUES)))

print("Running converged weak mean-field alignment sweep...")

for i, noise in enumerate(NOISE_VALUES):
    for j, align in enumerate(ALIGN_VALUES):

        ratios = []

        for run in range(RUNS):

            states = np.array([random_state() for _ in range(N)])

            # thermalize
            for _ in range(THERM):
                states = evolve(states, noise, align)

            # evolve
            for _ in range(STEPS):
                states = evolve(states, noise, align)

            ratios.append(compute_ratio(states))

        results[i, j] = np.mean(ratios)

        print(f"noise={noise:.3f}, align={align:.3f} → g'/g={results[i,j]:.3f}")

# ============================================================
# PLOT
# ============================================================

plt.figure(figsize=(8,6))

plt.imshow(
    results,
    origin='lower',
    aspect='auto',
    extent=[
        ALIGN_VALUES[0], ALIGN_VALUES[-1],
        NOISE_VALUES[0], NOISE_VALUES[-1]
    ]
)

plt.colorbar(label="g'/g (averaged)")

plt.xlabel("Mean-field alignment strength")
plt.ylabel("Noise")

plt.title("Emergent coupling ratio g'/g (converged weak mean-field alignment)")

plt.show()