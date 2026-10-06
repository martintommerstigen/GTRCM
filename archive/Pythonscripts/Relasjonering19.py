# Relasjonering_structure_test.py

import numpy as np
import matplotlib.pyplot as plt
from scipy.stats import spearmanr

np.random.seed(42)

# -------------------------------
# SYSTEMS
# -------------------------------

n = 400
x = np.linspace(0, 10, n)

# Chaos
chaos = np.zeros(n)
r = 3.9
chaos[0] = 0.5
for i in range(1, n):
    chaos[i] = r * chaos[i-1] * (1 - chaos[i-1])

# Discontinuous
step = np.where(x < 5, 1.0, 3.0)
spikes = step.astype(float)
spikes[::20] += np.random.uniform(-3, 3, len(spikes[::20]))

# Random walk
rw = np.cumsum(np.random.normal(0, 1, n))

# Noise
noise = np.random.normal(0, 1, n)

systems = [
    (x, chaos, "Chaos"),
    (x, spikes, "Discontinuous"),
    (x, rw, "RandomWalk"),
    (x, noise, "Noise")
]

# -------------------------------
# MEASUREMENTS
# -------------------------------

def coherence(x):
    return 1.0 / (1.0 + 1.5 * x)

def local(true, x):
    c = coherence(x)
    return true + np.random.normal(0, 1/(c+1e-6), len(x))

def global_(true, x):
    c = coherence(x)
    distortion = 1 + 0.3*(1-c)**2
    return true * distortion + np.random.normal(0, 2/(c+1e-6), len(x))

# -------------------------------
# PIPELINE (minimal)
# -------------------------------

def pipeline(true, x):
    l = local(true, x)
    g = global_(true, x)

    # bevisst enkel: ingen fancy tricks
    return (g - true) - (l - true)

# -------------------------------
# STRUCTURE METRICS
# -------------------------------

def curvature_sign(y):
    second = np.diff(y, n=2)
    return np.sign(second)

def monotonic_changes(y):
    dy = np.diff(y)
    signs = np.sign(dy)
    return np.sum(np.abs(np.diff(signs)) > 0)

def prepare(y):
    y = y[np.isfinite(y)]
    return y

# -------------------------------
# RUN
# -------------------------------

curves = []
names = []

for z, true, name in systems:
    y = pipeline(true, z)
    y = prepare(y)
    y = (y - np.mean(y)) / (np.std(y)+1e-8)  # mild normalization
    curves.append(y)
    names.append(name)

# truncate to same length
min_len = min(len(c) for c in curves)
curves = [c[:min_len] for c in curves]

# -------------------------------
# METRIC COMPARISON
# -------------------------------

print("\n--- STRUCTURE TEST ---")

for i in range(len(curves)):
    for j in range(i+1, len(curves)):

        a = curves[i]
        b = curves[j]

        # 1. Rank correlation
        rho, _ = spearmanr(a, b)

        # 2. Curvature sign agreement
        cs_a = curvature_sign(a)
        cs_b = curvature_sign(b)

        n = min(len(cs_a), len(cs_b))
        cs_match = np.mean(cs_a[:n] == cs_b[:n])

        # 3. Monotonic similarity
        m_a = monotonic_changes(a)
        m_b = monotonic_changes(b)

        mono_diff = abs(m_a - m_b) / (len(a)+1e-8)

        print(f"\n{names[i]} vs {names[j]}")
        print(f"Spearman rho: {rho:.3f}")
        print(f"Curvature match: {cs_match:.3f}")
        print(f"Monotonic diff: {mono_diff:.3f}")

# -------------------------------
# VISUAL (optional sanity check)
# -------------------------------

plt.figure(figsize=(8,4))

for c, name in zip(curves, names):
    plt.plot(c, label=name)

plt.title("Structure comparison (raw)")
plt.legend()
plt.grid()
plt.show()