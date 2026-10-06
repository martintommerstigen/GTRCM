# Relasjonering_pipeline_test.py

import numpy as np
import matplotlib.pyplot as plt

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
spikes = step.copy().astype(float)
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
# DIFFERENT PIPELINES
# -------------------------------

def rolling_var(y, w=10):
    return np.array([np.var(y[max(0, i-w):i+1]) for i in range(len(y))])

def diff(y):
    return np.diff(y, prepend=y[0])

def abs_signal(y):
    return np.abs(y)

def normalize_std(x):
    return (x - np.mean(x)) / (np.std(x)+1e-8)

def normalize_minmax(x):
    return (x - np.min(x)) / (np.max(x)-np.min(x)+1e-8)

def central(x):
    n = len(x)
    return x[int(0.1*n):int(0.9*n)]

# -------------------------------
# PIPELINE VARIANTS
# -------------------------------

def pipeline_variant(true, x, mode):
    l = local(true, x)
    g = global_(true, x)

    if mode == "variance_ratio":
        vl = rolling_var(l - true)
        vg = rolling_var(g - true)
        out = vg / (vl + 1e-8)

    elif mode == "difference":
        out = (g - true) - (l - true)

    elif mode == "derivative":
        out = diff(g) - diff(l)

    elif mode == "absolute":
        out = abs_signal(g) - abs_signal(l)

    else:
        raise ValueError

    return out

# -------------------------------
# TEST ALL PIPELINES
# -------------------------------

modes = ["variance_ratio", "difference", "derivative", "absolute"]

for mode in modes:

    curves = []

    for z, true, name in systems:
        y = pipeline_variant(true, z, mode)

        # try different normalization strategies
        y1 = normalize_std(y)
        y2 = normalize_minmax(y)

        # try both sorted and unsorted
        curves.append(("std_sorted", np.sort(y1)))
        curves.append(("std_raw", y1))
        curves.append(("minmax_sorted", np.sort(y2)))
        curves.append(("minmax_raw", y2))

    # -------------------------------
    # ALIGNMENT TEST
    # -------------------------------

    def align(a, b):
        scale = np.std(b) / (np.std(a)+1e-8)
        shift = np.mean(b) - scale * np.mean(a)
        return scale*a + shift

    print(f"\n--- MODE: {mode} ---")

    ref = curves[0][1]

    distances = []

    for label, c in curves[1:]:
        c = central(c[np.isfinite(c)])

        ref_cut = central(ref[np.isfinite(ref)])

        n = min(len(c), len(ref_cut))
        c = c[:n]
        r = ref_cut[:n]

        before = np.mean(np.abs(c - r))

        c_aligned = align(c, r)

        after = np.mean(np.abs(c_aligned - r))

        distances.append((before, after))

    before_mean = np.mean([d[0] for d in distances])
    after_mean = np.mean([d[1] for d in distances])

    print("Before:", before_mean)
    print("After :", after_mean)

    if after_mean < before_mean:
        print("✔ survives pipeline change")
    else:
        print("❌ breaks")

# -------------------------------
# VISUAL CHECK (last mode)
# -------------------------------

plt.figure(figsize=(10,4))

for label, c in curves[:4]:
    plt.plot(np.sort(c), label=label)

plt.title(f"Visual check ({mode})")
plt.legend()
plt.grid()

plt.show()