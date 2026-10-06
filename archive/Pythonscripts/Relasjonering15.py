# Relasjonering15_core_invariant.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CORE
# -------------------------------

def coherence(x):
    return 1.0 / (1.0 + 1.5 * x)

def local_measurement(true, x):
    coh = coherence(x)
    noise = np.random.normal(0, 1/coh, len(x))
    return true + noise

def global_measurement(true, x):
    coh = coherence(x)
    distortion = 1 + 0.2*(1-coh)**2
    noise = np.random.normal(0, 1.5/coh, len(x))
    return true*distortion + noise

def rolling_var(y, w=10):
    return np.array([np.var(y[max(0,i-w):i+1]) for i in range(len(y))])

def normalize(x):
    return (x - np.mean(x)) / np.std(x)

def curve_distance(a, b):
    n = min(len(a), len(b))
    return np.mean(np.abs(a[:n] - b[:n]))

def central_region(x, low=0.1, high=0.9):
    n = len(x)
    return x[int(n*low):int(n*high)]

# -------------------------------
# SYSTEMS
# -------------------------------

def H(z):
    return 70*np.sqrt(0.3*(1+z)**3 + 0.7)

z1 = np.linspace(0.01, 2, 300)
true1 = H(z1)

z2 = np.linspace(0, 10, 300)
true2 = np.sin(z2) + 0.5*np.cos(2*z2)

z3 = np.linspace(0, 20, 300)
true3 = np.sin(z3) * np.cos(z3*0.5)

systems = [
    (z1, true1, "Cosmo"),
    (z2, true2, "Signal"),
    (z3, true3, "Field")
]

ratios = []
names = []

# -------------------------------
# GENERATE DATA
# -------------------------------

for z, true, name in systems:
    local = local_measurement(true, z)
    global_ = global_measurement(true, z)

    res_l = local - true
    res_g = global_ - true

    var_l = rolling_var(res_l)
    var_g = rolling_var(res_g)

    ratio = var_g / (var_l + 1e-8)

    ratios.append(ratio)
    names.append(name)

# -------------------------------
# FULL COLLAPSE (reference)
# -------------------------------

full_curves = []

for r in ratios:
    r = r[np.isfinite(r)]
    r_norm = normalize(r)
    full_curves.append(np.sort(r_norm))

# -------------------------------
# CORE COLLAPSE (det viktige)
# -------------------------------

core_curves = []

for r in ratios:
    r = r[np.isfinite(r)]
    r_norm = normalize(r)
    r_sorted = np.sort(r_norm)

    core = central_region(r_sorted, 0.1, 0.9)
    core_curves.append(core)

# -------------------------------
# PLOTTING
# -------------------------------

plt.figure(figsize=(10,4))

# FULL
plt.subplot(1,2,1)
for c, name in zip(full_curves, names):
    plt.plot(c, label=name)
plt.title("Full distribution")
plt.legend()
plt.grid()

# CORE
plt.subplot(1,2,2)
for c, name in zip(core_curves, names):
    plt.plot(c, label=name)
plt.title("Core invariant region")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()

# -------------------------------
# METRICS
# -------------------------------

# full distance
d_full = [
    curve_distance(full_curves[0], full_curves[1]),
    curve_distance(full_curves[1], full_curves[2]),
    curve_distance(full_curves[0], full_curves[2]),
]

# core distance
d_core = [
    curve_distance(core_curves[0], core_curves[1]),
    curve_distance(core_curves[1], core_curves[2]),
    curve_distance(core_curves[0], core_curves[2]),
]

print("\n--- INVARIANT ANALYSIS ---")

print("\nFULL distances:", d_full)
print("FULL avg:", np.mean(d_full))

print("\nCORE distances:", d_core)
print("CORE avg:", np.mean(d_core))

improvement = np.mean(d_full) - np.mean(d_core)
print("\nImprovement (full -> core):", improvement)

# -------------------------------
# INTERPRETATION
# -------------------------------

if np.mean(d_core) < 0.1:
    print("✔ Strong core invariant")
elif np.mean(d_core) < 0.2:
    print("⚠ Moderate core structure")
else:
    print("❌ No clear invariant")

if improvement > 0.05:
    print("✔ Core significantly more stable than tails")
else:
    print("⚠ No strong separation core vs tail")