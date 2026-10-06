# Relasjonering13_invariant_test.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CORE (GTRCM-inspired)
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
# SYSTEM DEFINITIONS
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
# HISTOGRAMS
# -------------------------------

plt.figure(figsize=(12,4))

for i, (r, name) in enumerate(zip(ratios, names)):
    plt.subplot(1,3,i+1)
    plt.hist(r, bins=30)
    plt.title(name)

plt.suptitle("Variance ratio distributions")
plt.tight_layout()
plt.show()

# -------------------------------
# POWER LAW TEST
# -------------------------------

def power_law_fit(data):
    data = data[data > 0]
    logx = np.log(data)

    hist, bins = np.histogram(logx, bins=30)
    centers = (bins[:-1] + bins[1:]) / 2

    slope = np.polyfit(centers, np.log(hist+1), 1)[0]
    return slope

alphas = [power_law_fit(r) for r in ratios]

print("\n--- STRUCTURE TEST ---")
print("Power-law slopes:", alphas)
print("Spread:", np.std(alphas))

# -------------------------------
# INVARIANT COLLAPSE TEST
# -------------------------------

def normalize(x):
    return (x - np.mean(x)) / np.std(x)

plt.figure(figsize=(6,4))

for r, name in zip(ratios, names):
    r_clean = r[np.isfinite(r)]
    r_norm = normalize(r_clean)
    sorted_vals = np.sort(r_norm)
    plt.plot(sorted_vals, label=name)

plt.legend()
plt.title("Invariant collapse test")
plt.xlabel("Sorted index")
plt.ylabel("Normalized value")
plt.grid()

plt.show()