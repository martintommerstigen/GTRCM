# Relasjonering17_stress_test.py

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
    noise = np.random.normal(0, 1/(coh + 1e-6), len(x))
    return true + noise

def global_measurement(true, x):
    coh = coherence(x)
    distortion = 1 + 0.3*(1 - coh)**2
    noise = np.random.normal(0, 2.0/(coh + 1e-6), len(x))
    return true * distortion + noise

def rolling_var(y, w=10):
    return np.array([
        np.var(y[max(0, i-w):i+1]) for i in range(len(y))
    ])

def normalize(x):
    return (x - np.mean(x)) / (np.std(x) + 1e-8)

def central_region(x, low=0.1, high=0.9):
    n = len(x)
    return x[int(n*low):int(n*high)]

# -------------------------------
# EXTREME SYSTEMS
# -------------------------------

n = 400
x = np.linspace(0, 10, n)

# 1. KAOTISK (logistic map)
chaos = np.zeros(n)
r = 3.9
chaos[0] = 0.5
for i in range(1, n):
    chaos[i] = r * chaos[i-1] * (1 - chaos[i-1])

# 2. DISKONTINUERLIG (FIXED dtype)
step = np.where(x < 5, 1.0, 3.0)  # <-- FIX: float
spikes = step.copy()
spikes[::20] += np.random.uniform(-3, 3, len(spikes[::20]))

# 3. RANDOM WALK
rw = np.cumsum(np.random.normal(0, 1, n))

# 4. REN STØY
noise = np.random.normal(0, 1, n)

systems = [
    (x, chaos, "Chaos"),
    (x, spikes, "Discontinuous"),
    (x, rw, "RandomWalk"),
    (x, noise, "Noise")
]

ratios = []
names = []

# -------------------------------
# PIPELINE
# -------------------------------

for z, true, name in systems:
    local = local_measurement(true, z)
    global_ = global_measurement(true, z)

    res_l = local - true
    res_g = global_ - true

    var_l = rolling_var(res_l)
    var_g = rolling_var(res_g)

    ratio = var_g / (var_l + 1e-8)

    r = ratio[np.isfinite(ratio)]
    r = normalize(r)
    r = np.sort(r)
    r = central_region(r)

    ratios.append(r)
    names.append(name)

# -------------------------------
# ALIGNMENT
# -------------------------------

def align(source, target):
    a = np.std(target) / (np.std(source) + 1e-8)
    b = np.mean(target) - a * np.mean(source)
    return a * source + b, a, b

ref = ratios[0]

aligned = [ref]
params = [(1.0, 0.0)]

for r in ratios[1:]:
    r_aligned, a, b = align(r, ref)
    aligned.append(r_aligned)
    params.append((a, b))

# -------------------------------
# DISTANCE
# -------------------------------

def dist(a, b):
    n = min(len(a), len(b))
    return np.mean(np.abs(a[:n] - b[:n]))

d_before = []
d_after = []

for i in range(len(ratios)):
    for j in range(i+1, len(ratios)):
        d_before.append(dist(ratios[i], ratios[j]))
        d_after.append(dist(aligned[i], aligned[j]))

# -------------------------------
# PLOTTING
# -------------------------------

plt.figure(figsize=(10, 4))

# BEFORE
plt.subplot(1, 2, 1)
for r, name in zip(ratios, names):
    plt.plot(r, label=name)
plt.title("Before alignment (stress)")
plt.legend()
plt.grid()

# AFTER
plt.subplot(1, 2, 2)
for r, name in zip(aligned, names):
    plt.plot(r, label=name)
plt.title("After alignment (stress)")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()

# -------------------------------
# RESULTS
# -------------------------------

print("\n--- STRESS TEST ---")

print("\nParameters (scale, shift):")
for name, (a, b) in zip(names, params):
    print(f"{name}: a={a:.3f}, b={b:.3f}")

print("\nDistance BEFORE avg:", np.mean(d_before))
print("Distance AFTER avg:", np.mean(d_after))

improvement = np.mean(d_before) - np.mean(d_after)
print("\nImprovement:", improvement)

# -------------------------------
# INTERPRETATION
# -------------------------------

if np.mean(d_after) < 0.1:
    print("🔥 Survives chaos (strong invariant)")
elif np.mean(d_after) < 0.2:
    print("⚠ Partial survival")
else:
    print("❌ Breaks under stress")

if improvement > 0.05:
    print("✔ Alignment still meaningful")
else:
    print("⚠ Alignment not meaningful")