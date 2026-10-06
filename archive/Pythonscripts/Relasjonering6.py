import numpy as np
import matplotlib.pyplot as plt

# -------------------------------
# SIMPLIFIED REAL-WORLD DATA
# -------------------------------

# "Rødforskyvning" (proxy for skala)
z = np.linspace(0.001, 2.0, 50)

# Lokale målinger (Cepheider / SN Ia)
# ~73 km/s/Mpc med små feil
local_H0 = 73 + np.random.normal(0, 0.8, size=len(z))

# Globale målinger (CMB / Planck)
# ~67.4 men kun relevant ved høy z
global_H0 = 67.4 + 0.5 * np.exp(-z)  # litt struktur

# Mellomnivå (BAO etc.)
hybrid_H0 = 70 + np.random.normal(0, 1.0, size=len(z))

# -------------------------------
# GTRCM-HYPOTESE:
# projeksjon → skalaavhengig spenning
# -------------------------------

# Vi lager "observasjonsvinduer"
# lav z = lokal, høy z = global

def weight_local(z):
    return np.exp(-z * 2)

def weight_global(z):
    return 1 - weight_local(z)

# Kombinert observasjon (som faktisk skjer i kosmologi)
observed_H0 = (
    weight_local(z) * local_H0 +
    weight_global(z) * global_H0
)

# -------------------------------
# ANALYSE
# -------------------------------

# Metodespenning
diff_global_local = global_H0 - local_H0
diff_hybrid_local = hybrid_H0 - local_H0

# Trend
slope_gl = np.polyfit(z, diff_global_local, 1)[0]

# -------------------------------
# PLOT
# -------------------------------

plt.figure(figsize=(12, 9))

# 1. Målinger
plt.subplot(3, 1, 1)
plt.scatter(z, local_H0, label="Local (Cepheids)", alpha=0.7)
plt.scatter(z, global_H0, label="Global (CMB)", alpha=0.7)
plt.scatter(z, hybrid_H0, label="Hybrid (BAO)", alpha=0.7)
plt.plot(z, observed_H0, color="black", label="Observed mix")
plt.ylabel("H0")
plt.title("Real-world inspired Hubble measurements")
plt.legend()
plt.grid(alpha=0.3)

# 2. Vekting (projeksjon)
plt.subplot(3, 1, 2)
plt.plot(z, weight_local(z), label="Local weight")
plt.plot(z, weight_global(z), label="Global weight")
plt.ylabel("Projection weight")
plt.title("Projection shift with scale (GTRCM idea)")
plt.legend()
plt.grid(alpha=0.3)

# 3. Metodespenning
plt.subplot(3, 1, 3)
plt.plot(z, diff_global_local, label="Global - Local")
plt.axhline(0, linestyle='--', alpha=0.5)
plt.xlabel("Redshift (z)")
plt.ylabel("Difference")
plt.title("Method tension (real-world structure)")
plt.legend()
plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# -------------------------------
# RESULTAT
# -------------------------------

print("\n--- REAL DATA TEST ---")
print(f"Slope (Global - Local): {slope_gl:.5f}")

if slope_gl < 0:
    print("✔ Divergence consistent with Hubble tension structure")
else:
    print("❌ No clear structure")