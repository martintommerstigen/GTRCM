import numpy as np
import matplotlib.pyplot as plt

np.random.seed(7)

# ============================================
# CONFIG
# ============================================

N_SYSTEMS = 4000
STEPS = 200

DT = 0.03

OMEGA_A = 2.0   # egenfase attractor A
OMEGA_B = 2.0   # egenfase attractor B

COUPLING = 0.06
NOISE = 0.0  # viktig: slå av støy først

# fase-offset vi skanner over (som dobbelspalte)
phi_values = np.linspace(0, 2*np.pi, 60)

results = []

# ============================================
# INITIAL STATE (KOMPLEKS)
# ============================================

def init_state():
    psi = np.random.uniform(-1,1,2) + 1j*np.random.uniform(-1,1,2)
    return psi / np.linalg.norm(psi)

# ============================================
# RELATIONAL DYNAMICS (INGEN HARDCODET QM)
# ============================================

def evolve(psi):

    # egen fase-evolusjon (lokal "frekvens")
    psi[0] *= np.exp(1j * OMEGA_A * DT)
    psi[1] *= np.exp(1j * OMEGA_B * DT)

    # relasjonering (kobling mellom attractorer)
    d0 = psi[1] - psi[0]
    d1 = psi[0] - psi[1]

    psi[0] += COUPLING * d0 * DT
    psi[1] += COUPLING * d1 * DT

    # normalisering (bevarer "total sannsynlighet")
    norm = np.linalg.norm(psi)
    if norm > 0:
        psi /= norm

    return psi

# ============================================
# MEASUREMENT
# ============================================

def measure(psi):
    probs = np.abs(psi)**2
    probs /= np.sum(probs)
    return probs

# ============================================
# EXPERIMENT
# ============================================

for phi in phi_values:

    total_prob_A = 0.0

    for _ in range(N_SYSTEMS):

        psi = init_state()

        # 🔥 injiser faseforskjell (uten å summere amplituder)
        psi[1] *= np.exp(1j * phi)

        for _ in range(STEPS):
            psi = evolve(psi)

        probs = measure(psi)

        total_prob_A += probs[0]

    avg = total_prob_A / N_SYSTEMS
    results.append(avg)

results = np.array(results)

# normaliser for visning
results = (results - results.min()) / (results.max() - results.min())

# ============================================
# PLOT
# ============================================

plt.plot(phi_values, results)
plt.title("GTRCM Emergent Interference Test")
plt.xlabel("Injected phase difference")
plt.ylabel("Relative probability (A)")
plt.grid(True)
plt.show()

# ============================================
# PRINT CHECK
# ============================================

print("\n--- EMERGENT INTERFERENCE TEST ---\n")
print(f"Min: {results.min():.4f}")
print(f"Max: {results.max():.4f}")
print(f"Range: {(results.max() - results.min()):.4f}")