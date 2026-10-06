# ============================================================
# GTRCM_PARAMETER_SWEEP_NOISE_ALIGNMENT.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 50
DIM = 2
STEPS = 120
THERM = 80

NOISE_VALUES = np.linspace(0.0, 0.1, 12)
ALIGN_VALUES = np.linspace(0.0, 1.0, 12)

# ============================================================
# PAULI
# ============================================================

sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

# ============================================================
# STATE INIT
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j*np.random.randn(DIM)
    return s / np.linalg.norm(s)

# ============================================================
# EVOLUTION
# ============================================================

def evolve(states, noise, align_strength):

    new_states = np.zeros_like(states, dtype=complex)

    for i in range(N):

        total = np.zeros(DIM, dtype=complex)

        for j in range(N):
            if i == j:
                continue

            overlap = np.vdot(states[i], states[j])
            phase = np.exp(1j * np.angle(overlap))

            total += phase * states[j]

        # 🔥 Higgs-like alignment term
        phi_dir = sigma_z @ states[i]
        total += align_strength * phi_dir

        # noise
        total += noise * (np.random.randn(DIM) + 1j*np.random.randn(DIM))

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

    g = den / count
    g_prime = num / count

    return g_prime / g

# ============================================================
# MAIN SWEEP
# ============================================================

results = np.zeros((len(NOISE_VALUES), len(ALIGN_VALUES)))

print("Running parameter sweep...")

for i, noise in enumerate(NOISE_VALUES):
    for j, align in enumerate(ALIGN_VALUES):

        states = np.array([random_state() for _ in range(N)])

        # thermalize
        for _ in range(THERM):
            states = evolve(states, noise, align)

        # measure
        for _ in range(STEPS):
            states = evolve(states, noise, align)

        ratio = compute_ratio(states)

        results[i, j] = ratio

        print(f"noise={noise:.3f}, align={align:.3f} → g'/g={ratio:.3f}")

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

plt.colorbar(label="g'/g")

plt.xlabel("Alignment strength (Higgs)")
plt.ylabel("Noise")

plt.title("Emergent coupling ratio g'/g")

plt.show()