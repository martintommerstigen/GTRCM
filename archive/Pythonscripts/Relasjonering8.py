import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# TRUE COSMOLOGY
# -------------------------------

H0 = 70
Omega_m = 0.3
Omega_L = 0.7

def H_true(z):
    return H0 * np.sqrt(Omega_m * (1 + z)**3 + Omega_L)

# -------------------------------
# COHERENCE (GTRCM)
# -------------------------------

def coherence(z):
    return 1.0 / (1.0 + 1.5 * z)

# -------------------------------
# MEASUREMENTS
# -------------------------------

def local_measurement(z):
    coh = coherence(z)
    noise = np.random.normal(0, 1.0 * (1/coh), size=len(z))
    return H_true(z) + noise

def global_measurement(z):
    coh = coherence(z)
    distortion = 1 + 0.15 * (1 - coh)**2
    noise = np.random.normal(0, 1.5 * (1/coh), size=len(z))
    return H_true(z) * distortion + noise

# -------------------------------
# DATA
# -------------------------------

z = np.linspace(0.01, 2.0, 200)

true_vals = H_true(z)
local = local_measurement(z)
global_ = global_measurement(z)

# -------------------------------
# SMOOTHING (CRITICAL)
# -------------------------------

def smooth(y, window=15):
    return np.convolve(y, np.ones(window)/window, mode='same')

local_s = smooth(local)
global_s = smooth(global_)

# -------------------------------
# POLY FIT (ROBUST SHAPE)
# -------------------------------

fit_local = np.polyfit(z, local_s, 3)
fit_global = np.polyfit(z, global_s, 3)

curve_local = np.polyval(fit_local, z)
curve_global = np.polyval(fit_global, z)

# -------------------------------
# CURVATURE (SHAPE TEST)
# -------------------------------

curv_local = np.gradient(np.gradient(curve_local))
curv_global = np.gradient(np.gradient(curve_global))

curv_diff = curv_global - curv_local

# -------------------------------
# METRICS
# -------------------------------

curv_strength = np.mean(np.abs(curv_diff))
trend = np.polyfit(z, curv_diff, 1)[0]

# -------------------------------
# PLOTS
# -------------------------------

plt.figure(figsize=(12, 10))

# 1. Smoothed curves
plt.subplot(3, 1, 1)
plt.plot(z, true_vals, label="True", linewidth=2)
plt.plot(z, local_s, label="Local (smoothed)", alpha=0.7)
plt.plot(z, global_s, label="Global (smoothed)", alpha=0.7)
plt.title("Smoothed H(z)")
plt.legend()
plt.grid(alpha=0.3)

# 2. Fitted curves
plt.subplot(3, 1, 2)
plt.plot(z, curve_local, label="Local fit")
plt.plot(z, curve_global, label="Global fit")
plt.title("Fitted curves (geometry)")
plt.legend()
plt.grid(alpha=0.3)

# 3. Curvature difference
plt.subplot(3, 1, 3)
plt.plot(z, curv_diff, label="Curvature difference")
plt.axhline(0, linestyle='--', alpha=0.5)
plt.title("GTRCM test: shape divergence")
plt.xlabel("z")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# -------------------------------
# RESULT
# -------------------------------

print("\n--- GTRCM SMOOTHED TEST ---")
print(f"Curvature strength: {curv_strength:.5f}")
print(f"Curvature trend slope: {trend:.5f}")

if curv_strength > 0.02:
    print("✔ SHAPE DIVERGENCE DETECTED")
else:
    print("❌ Only scaling, no real geometry change")