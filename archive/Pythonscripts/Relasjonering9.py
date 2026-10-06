import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# CONFIG
# -------------------------------

N_RUNS = 50
WINDOWS = [10, 20, 30]
POLY_DEGREES = [2, 3, 4]

z = np.linspace(0.01, 2.0, 200)

# -------------------------------
# TRUE MODEL
# -------------------------------

H0 = 70
Omega_m = 0.3
Omega_L = 0.7

def H_true(z):
    return H0 * np.sqrt(Omega_m * (1 + z)**3 + Omega_L)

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
# UTILITIES
# -------------------------------

def smooth(y, window):
    return np.convolve(y, np.ones(window)/window, mode='same')

def curvature(y):
    return np.gradient(np.gradient(y))

# -------------------------------
# STORAGE
# -------------------------------

results = []

# -------------------------------
# MONTE CARLO LOOP
# -------------------------------

for run in range(N_RUNS):
    np.random.seed(run)

    local = local_measurement(z)
    global_ = global_measurement(z)

    for w in WINDOWS:
        local_s = smooth(local, w)
        global_s = smooth(global_, w)

        for deg in POLY_DEGREES:

            # Fit
            fit_l = np.polyfit(z, local_s, deg)
            fit_g = np.polyfit(z, global_s, deg)

            curve_l = np.polyval(fit_l, z)
            curve_g = np.polyval(fit_g, z)

            # Curvature
            curv_l = curvature(curve_l)
            curv_g = curvature(curve_g)

            diff = curv_g - curv_l

            strength = np.mean(np.abs(diff))
            slope = np.polyfit(z, diff, 1)[0]

            results.append({
                "strength": strength,
                "slope": slope
            })

# -------------------------------
# ANALYSIS
# -------------------------------

strengths = np.array([r["strength"] for r in results])
slopes = np.array([r["slope"] for r in results])

mean_strength = np.mean(strengths)
std_strength = np.std(strengths)

mean_slope = np.mean(slopes)
std_slope = np.std(slopes)

# Stability score (VERY important)
stability = mean_strength / (std_strength + 1e-8)

# -------------------------------
# PRINT RESULTS
# -------------------------------

print("\n--- ROBUST GTRCM TEST ---")
print(f"Mean curvature strength: {mean_strength:.6f}")
print(f"Std curvature strength : {std_strength:.6f}")
print(f"Stability score        : {stability:.2f}")

print(f"\nMean slope: {mean_slope:.6f}")
print(f"Slope std : {std_slope:.6f}")

# -------------------------------
# INTERPRETATION
# -------------------------------

if stability > 3 and mean_strength > 0.01:
    print("\n✔ STRONG EVIDENCE of structural divergence (GTRCM supported)")
elif stability > 2:
    print("\n⚠ Moderate evidence (needs real data)")
else:
    print("\n❌ Not robust (likely artifact or scaling effect)")

# -------------------------------
# VISUAL DISTRIBUTION
# -------------------------------

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.hist(strengths, bins=20)
plt.title("Curvature strength distribution")

plt.subplot(1,2,2)
plt.hist(slopes, bins=20)
plt.title("Slope distribution")

plt.tight_layout()
plt.show()