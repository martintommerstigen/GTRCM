# Relasjonering16_alignment_test.py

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

    r = ratio[np.isfinite(ratio)]
    r = normalize(r)
    r = np.sort(r)
    r = central_region(r)

    ratios.append(r)
    names.append(name)

# -------------------------------
# ALIGNMENT (scale + shift)
# -------------------------------

def align(source, target):
    # find best a, b such that: a*x + b ≈ target
    x = source
    y = target

    a = np.std(y) / (np.std(x) + 1e-8)
    b = np.mean(y) - a*np.mean(x)

    return a*x + b, a, b

# align all to Cosmo
ref = ratios[0]

aligned = [ref]
params = [(1,0)]

for r in ratios[1:]:
    r_aligned, a, b = align(r, ref)
    aligned.append(r_aligned)
    params.append((a,b))

# -------------------------------
# DISTANCE FUNCTION
# -------------------------------

def dist(a, b):
    n = min(len(a), len(b))
    return np.mean(np.abs(a[:n] - b[:n]))

# before alignment
d_before = [
    dist(ratios[0], ratios[1]),
    dist(ratios[1], ratios[2]),
    dist(ratios[0], ratios[2]),
]

# after alignment
d_after = [
    dist(aligned[0], aligned[1]),
    dist(aligned[1], aligned[2]),
    dist(aligned[0], aligned[2]),
]

# -------------------------------
# PLOTTING
# -------------------------------

plt.figure(figsize=(10,4))

# before
plt.subplot(1,2,1)
for r, name in zip(ratios, names):
    plt.plot(r, label=name)
plt.title("Before alignment")
plt.legend()
plt.grid()

# after
plt.subplot(1,2,2)
for r, name in zip(aligned, names):
    plt.plot(r, label=name)
plt.title("After alignment")
plt.legend()
plt.grid()

plt.tight_layout()
plt.show()

# -------------------------------
# RESULTS
# -------------------------------

print("\n--- ALIGNMENT TEST ---")

print("\nParameters (scale, shift):")
for name, (a,b) in zip(names, params):
    print(f"{name}: a={a:.3f}, b={b:.3f}")

print("\nDistance BEFORE:", d_before, "avg:", np.mean(d_before))
print("Distance AFTER:", d_after, "avg:", np.mean(d_after))

improvement = np.mean(d_before) - np.mean(d_after)
print("\nImprovement:", improvement)

# -------------------------------
# INTERPRETATION
# -------------------------------

if np.mean(d_after) < 0.05:
    print("✔ Strong universal structure (after transform)")
elif np.mean(d_after) < 0.15:
    print("⚠ Same structure, system-dependent deformation")
else:
    print("❌ Different structures")

if improvement > 0.05:
    print("✔ Alignment reveals hidden invariant")
else:
    print("⚠ No meaningful alignment improvement")