import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -----------------------------
# CONFIG
# -----------------------------

N_SYSTEMS = 4000
STEPS = 150

NOISE = 0.02
SELECTION_STRENGTH = 0.05

# -----------------------------
# DEFINER "TO SPALTER"
# -----------------------------

# to basisretninger (som spalter)
basis_A = np.array([1, 0])
basis_B = np.array([0, 1])

# komplekse amplituder (fase!)
psi_A = 1/np.sqrt(2) * np.exp(1j * 0)
psi_B = 1/np.sqrt(2) * np.exp(1j * np.pi)  # destruktiv interferens

# -----------------------------
# RESULTAT
# -----------------------------

counts = np.zeros(2)

for s in range(N_SYSTEMS):

    # starttilstand (reell dynamikk)
    state = np.random.uniform(-1, 1, 2)

    for t in range(STEPS):

        # relasjonell dynamikk (GTRCM-style)
        align_A = np.dot(state, basis_A)
        align_B = np.dot(state, basis_B)

        pull = basis_A * align_A + basis_B * align_B

        if np.linalg.norm(pull) > 0:
            pull = pull / np.linalg.norm(pull)

        state = state + SELECTION_STRENGTH * pull
        state += np.random.normal(0, NOISE, 2)

    # -----------------------------
    # KVANTEMÅLING MED FASE
    # -----------------------------

    proj_A = np.dot(state, basis_A)
    proj_B = np.dot(state, basis_B)

    # gjør om til "amplituder"
    psi_state_A = proj_A * psi_A
    psi_state_B = proj_B * psi_B

    # 🔥 interferens
    psi_total = psi_state_A + psi_state_B

    prob = np.abs(psi_total)**2

    # fordel mellom A og B (for enkelhet)
    if np.real(psi_total) > 0:
        counts[0] += prob
    else:
        counts[1] += prob

# normaliser
counts /= np.sum(counts)

print("\n--- INTERFERENCE TEST ---\n")
print(f"Channel A: {counts[0]:.4f}")
print(f"Channel B: {counts[1]:.4f}")

# plot
plt.bar(["A","B"], counts)
plt.title("Interference Result")
plt.ylabel("Probability")
plt.show()