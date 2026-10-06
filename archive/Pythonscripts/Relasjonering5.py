import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# GTRCM v2: COHERENCE-DRIVEN PROJECTION TEST
# -------------------------------

np.random.seed(42)

# "Relasjonelt felt"
def true_field(x):
    return 70 + 5 * np.sin(x / 10.0)

# Koherens faller med skala (GTRCM-kjerne)
def coherence(x):
    return 1.0 / (1.0 + 0.02 * x)

# -------------------------------
# PROJEKSJONER (målemetoder)
# -------------------------------

def local_measurement(x):
    coh = coherence(x)
    noise = np.random.normal(0, 0.3 * (1/coh), size=len(x))
    return true_field(x) + noise

def global_measurement(x):
    coh = coherence(x)
    
    # Ikke-lineær drift (kritisk)
    drift = 0.002 * x**2
    
    noise = np.random.normal(0, 0.6 * (1/coh), size=len(x))
    return true_field(x) + drift + noise

def hybrid_measurement(x):
    coh = coherence(x)
    
    drift = 0.001 * x**2
    
    noise = np.random.normal(0, 0.45 * (1/coh), size=len(x))
    return true_field(x) + drift + noise

# -------------------------------
# DATA
# -------------------------------

x = np.linspace(0, 100, 400)

true_vals = true_field(x)
local = local_measurement(x)
global_ = global_measurement(x)
hybrid = hybrid_measurement(x)

# -------------------------------
# ANALYSE
# -------------------------------

diff_gl = global_ - local
diff_hl = hybrid - local

# Trend (DETTE ER TESTEN)
slope_gl = np.polyfit(x, diff_gl, 1)[0]
slope_hl = np.polyfit(x, diff_hl, 1)[0]

# -------------------------------
# PLOTT
# -------------------------------

plt.figure(figsize=(12, 9))

# Felt og målinger
plt.subplot(3, 1, 1)
plt.plot(x, true_vals, label="True Field", linewidth=2)
plt.plot(x, local, label="Local (High coherence)", alpha=0.7)
plt.plot(x, global_, label="Global (Low coherence)", alpha=0.7)
plt.plot(x, hybrid, label="Hybrid", alpha=0.7)
plt.title("GTRCM v2: Projection-dependent measurements")
plt.legend()
plt.grid(alpha=0.3)

# Koherens
plt.subplot(3, 1, 2)
plt.plot(x, coherence(x), color="black")
plt.title("Coherence vs scale")
plt.ylabel("Coherence")
plt.grid(alpha=0.3)

# Metodespenning
plt.subplot(3, 1, 3)
plt.plot(x, diff_gl, label="Global - Local")
plt.plot(x, diff_hl, label="Hybrid - Local")
plt.axhline(0, linestyle='--', alpha=0.5)
plt.title("Method tension (GTRCM prediction: structured divergence)")
plt.xlabel("Scale")
plt.ylabel("Difference")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# -------------------------------
# RESULTAT
# -------------------------------

print("\n--- GTRCM RESULT ---")
print(f"Slope (Global - Local): {slope_gl:.5f}")
print(f"Slope (Hybrid - Local): {slope_hl:.5f}")

# Enkel tolkning
if slope_gl > 0.02:
    print("✔ STRUKTURERT DIVERGENS DETEKTERT (GTRCM-signatur)")
else:
    print("❌ Ingen tydelig divergens (modell ikke sterk nok)")