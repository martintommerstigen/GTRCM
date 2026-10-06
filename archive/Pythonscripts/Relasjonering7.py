import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# "True cosmology" (ΛCDM-lignende)
# -------------------------------

H0 = 70
Omega_m = 0.3
Omega_L = 0.7

def H_true(z):
    return H0 * np.sqrt(Omega_m * (1 + z)**3 + Omega_L)

# -------------------------------
# GTRCM: Koherens
# -------------------------------

def coherence(z):
    return 1.0 / (1.0 + 1.5 * z)

# -------------------------------
# PROJEKSJONER
# -------------------------------

def local_measurement(z):
    coh = coherence(z)
    noise = np.random.normal(0, 1.0 * (1/coh), size=len(z))
    return H_true(z) + noise

def global_measurement(z):
    coh = coherence(z)
    
    # KRITISK: ikke bare offset, men formendring
    distortion = 1 + 0.15 * (1 - coh)**2
    
    noise = np.random.normal(0, 1.5 * (1/coh), size=len(z))
    return H_true(z) * distortion + noise

def hybrid_measurement(z):
    coh = coherence(z)
    
    distortion = 1 + 0.08 * (1 - coh)**2
    
    noise = np.random.normal(0, 1.2 * (1/coh), size=len(z))
    return H_true(z) * distortion + noise

# -------------------------------
# DATA
# -------------------------------

z = np.linspace(0.01, 2.0, 200)

true_vals = H_true(z)
local = local_measurement(z)
global_ = global_measurement(z)
hybrid = hybrid_measurement(z)

# -------------------------------
# ANALYSE
# -------------------------------

# Forskjell i kurveform (ikke bare nivå)
diff_gl = global_ - local
diff_hl = hybrid - local

# Kurvehelning forskjell
curvature_gl = np.gradient(np.gradient(global_)) - np.gradient(np.gradient(local))

# -------------------------------
# PLOTT
# -------------------------------

plt.figure(figsize=(12, 10))

# 1. H(z)
plt.subplot(3, 1, 1)
plt.plot(z, true_vals, label="True H(z)", linewidth=2)
plt.plot(z, local, label="Local", alpha=0.7)
plt.plot(z, global_, label="Global", alpha=0.7)
plt.plot(z, hybrid, label="Hybrid", alpha=0.7)
plt.title("H(z) - Projection dependent measurements")
plt.ylabel("H(z)")
plt.legend()
plt.grid(alpha=0.3)

# 2. Differanse
plt.subplot(3, 1, 2)
plt.plot(z, diff_gl, label="Global - Local")
plt.plot(z, diff_hl, label="Hybrid - Local")
plt.axhline(0, linestyle='--', alpha=0.5)
plt.title("Method tension (level)")
plt.ylabel("Difference")
plt.legend()
plt.grid(alpha=0.3)

# 3. Kurveform (DETTE ER NØKKELEN)
plt.subplot(3, 1, 3)
plt.plot(z, curvature_gl, label="Curvature difference (Global vs Local)")
plt.axhline(0, linestyle='--', alpha=0.5)
plt.title("Curve-shape divergence (GTRCM signature)")
plt.xlabel("Redshift z")
plt.ylabel("Δ curvature")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# -------------------------------
# RESULTAT
# -------------------------------

print("\n--- H(z) TEST ---")

mean_diff = np.mean(diff_gl)
curv_strength = np.mean(np.abs(curvature_gl))

print(f"Mean level difference: {mean_diff:.3f}")
print(f"Curvature divergence strength: {curv_strength:.5f}")

if curv_strength > 0.05:
    print("✔ CURVE DIVERGENCE DETECTED (GTRCM-support)")
else:
    print("❌ No strong curve divergence")