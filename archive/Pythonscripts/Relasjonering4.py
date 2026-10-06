import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# GTRCM TEST: PROJECTION TENSION
# -------------------------------

np.random.seed(42)

# "Relasjonelt felt" (sann verdi)
def true_field(x):
    return 70 + 5 * np.sin(x / 10.0)  # analog til H0-variasjon

# Målemetoder (projeksjoner)
def local_measurement(x):
    noise = np.random.normal(0, 0.5, size=len(x))
    return true_field(x) + noise

def global_measurement(x):
    noise = np.random.normal(0, 1.5, size=len(x))
    drift = 0.02 * x  # skala-avhengig drift (GTRCM-signatur)
    return true_field(x) + drift + noise

def hybrid_measurement(x):
    noise = np.random.normal(0, 1.0, size=len(x))
    drift = 0.01 * x
    return true_field(x) + drift + noise

# "Avstand" / rødforskyvning
x = np.linspace(0, 100, 300)

# Generer data
true_vals = true_field(x)
local = local_measurement(x)
global_ = global_measurement(x)
hybrid = hybrid_measurement(x)

# -------------------------------
# ANALYSE
# -------------------------------

# Avvik mellom metoder
diff_local_global = global_ - local
diff_local_hybrid = hybrid - local

# -------------------------------
# PLOTT
# -------------------------------

plt.figure(figsize=(12, 8))

# 1. Felt og målinger
plt.subplot(2, 1, 1)
plt.plot(x, true_vals, label="True Field", linewidth=2)
plt.plot(x, local, label="Local (High coherence)", alpha=0.7)
plt.plot(x, global_, label="Global (Low coherence + drift)", alpha=0.7)
plt.plot(x, hybrid, label="Hybrid", alpha=0.7)
plt.title("GTRCM: Projection-dependent Measurements")
plt.ylabel("Measured value")
plt.legend()
plt.grid(alpha=0.3)

# 2. Metodespenning
plt.subplot(2, 1, 2)
plt.plot(x, diff_local_global, label="Global - Local")
plt.plot(x, diff_local_hybrid, label="Hybrid - Local")
plt.axhline(0, linestyle='--', alpha=0.5)
plt.title("Method Tension (Should grow with scale if GTRCM holds)")
plt.xlabel("Scale / Distance")
plt.ylabel("Difference")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# -------------------------------
# METRICS
# -------------------------------

print("\n--- GTRCM ANALYSIS ---")
print(f"Mean diff (Global-Local): {np.mean(diff_local_global):.3f}")
print(f"Slope of diff (trend): {np.polyfit(x, diff_local_global, 1)[0]:.5f}")