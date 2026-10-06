import numpy as np
import matplotlib.pyplot as plt

np.random.seed(11)

# ============================================
# CONFIG
# ============================================

N_SYSTEMS = 4000
STEPS = 150

DT = 0.05
COUPLING = 2.0

phi_values = np.linspace(0, 2*np.pi, 80)
results = []

# ============================================
# INIT
# ============================================

def init_state():
    psi = np.random.uniform(-1,1,2) + 1j*np.random.uniform(-1,1,2)
    return psi / np.linalg.norm(psi)

# ============================================
# RELATIONAL PHASE FIELD
# ============================================

def compute_field(psi, i):
    field = 0.0

    for j in range(len(psi)):
        if i == j:
            continue

        # 🔥 FASEFORSKJELL
        phase_diff = np.angle(psi[j]) - np.angle(psi[i])

        field += np.sin(phase_diff)

    return field

# ============================================
# EVOLUTION (UNITARY STYLE)
# ============================================

def evolve(psi):

    new_psi = psi.copy()

    for i in range(len(psi)):

        field = compute_field(psi, i)

        # 🔥 RIKTIG: ROTER ψ_i
        new_psi[i] += 1j * psi[i] * field * COUPLING * DT

    # normaliser (skal egentlig ikke trengs hvis perfekt)
    norm = np.linalg.norm(new_psi)
    if norm > 0:
        new_psi /= norm

    return new_psi

# ============================================
# MEASURE
# ============================================

def measure(psi):
    probs = np.abs(psi)**2
    return probs / np.sum(probs)

# ============================================
# EXPERIMENT
# ============================================

for phi in phi_values:

    total = 0.0

    for _ in range(N_SYSTEMS):

        psi = init_state()
        psi[1] *= np.exp(1j * phi)

        for _ in range(STEPS):
            psi = evolve(psi)

        total += measure(psi)[0]

    results.append(total / N_SYSTEMS)

results = np.array(results)
results = (results - results.min()) / (results.max() - results.min())

# ============================================
# PLOT
# ============================================

plt.plot(phi_values, results)
plt.title("Relational → Emergent Unitary (Fixed)")
plt.xlabel("Phase difference")
plt.ylabel("Relative probability (A)")
plt.grid(True)
plt.show()

print("\n--- FIXED UNITARY TEST ---\n")
print(f"Min: {results.min():.4f}")
print(f"Max: {results.max():.4f}")
print(f"Range: {(results.max() - results.min()):.4f}")