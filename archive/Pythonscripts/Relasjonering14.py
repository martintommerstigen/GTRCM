# Relasjonering14_collapse_test.py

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

# -------------------------------
# SYSTEMS (3 helt ulike)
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
# GENERATE RATIOS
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
# COLLAPSE TEST
# -------------------------------

def normalize(x):
    return (x - np.mean(x)) / np.std(x)

plt.figure(figsize=(7,5))

for r, name in zip(ratios, names):
    r = r[np.isfinite(r)]
    r_norm = normalize(r)
    r_sorted = np.sort(r_norm)

    plt.plot(r_sorted, label=name)

plt.title("Invariant Collapse Test")
plt.xlabel("Sorted index")
plt.ylabel("Normalized value")
plt.legend()
plt.grid()

plt.show()

# -------------------------------
# KVANTITATIV TEST (VIKTIG)
# -------------------------------

# Sammenlign kurvene direkte
def curve_distance(a, b):
    n = min(len(a), len(b))
    return np.mean(np.abs(a[:n] - b[:n]))

norm_curves = []

for r in ratios:
    r = r[np.isfinite(r)]
    r_norm = normalize(r)
    norm_curves.append(np.sort(r_norm))

d12 = curve_distance(norm_curves[0], norm_curves[1])
d23 = curve_distance(norm_curves[1], norm_curves[2])
d13 = curve_distance(norm_curves[0], norm_curves[2])

print("\n--- COLLAPSE TEST ---")
print("Cosmo vs Signal:", d12)
print("Signal vs Field:", d23)
print("Cosmo vs Field:", d13)

avg_dist = np.mean([d12, d23, d13])
print("Average distance:", avg_dist)

if avg_dist < 0.1:
    print("✔ STRONG collapse (possible invariant)")
elif avg_dist < 0.3:
    print("⚠ Partial collapse (shared structure)")
else:
    print("❌ No collapse (likely statistical artifact)")