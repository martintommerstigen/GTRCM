# ============================================================
# GTRCM_HIGGS_GAUGE_MINIMAL.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ============================================================
# CONFIG
# ============================================================

N = 60
DIM = 2
STEPS = 200

ETA = 0.05
PHI_COUPLING = 0.2
GAUGE_COUPLING = 0.1
NOISE = 0.01

MU2 = 1.0
LAMBDA = 1.0

# ============================================================
# INITIAL STATE
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# HIGGS FIELD
# ============================================================

phi = np.zeros((DIM, DIM), dtype=complex)

# ============================================================
# GAUGE FIELD (pairwise phases)
# ============================================================

A = np.random.randn(N, N) * 0.01  # antisymmetrisk senere

def gauge_U(i, j):
    return np.exp(-1j * A[i, j])

# ============================================================
# RELATION WITH GAUGE
# ============================================================

def relation(si, sj, phi, i, j):
    transported = gauge_U(i, j) * sj
    return np.vdot(si, phi @ transported)

# ============================================================
# UPDATE GAUGE FIELD
# ============================================================

def update_gauge(states, A):

    for i in range(N):
        for j in range(i+1, N):

            phase_diff = np.angle(np.vdot(states[i], states[j]))

            A[i, j] += GAUGE_COUPLING * phase_diff
            A[j, i] = -A[i, j]

    return A

# ============================================================
# UPDATE HIGGS
# ============================================================

def update_phi(states, phi):

    R = np.zeros((DIM, DIM), dtype=complex)

    for i in range(N):
        s = states[i].reshape(DIM,1)
        R += s @ s.conj().T

    R /= N

    phi_new = phi.copy()

    phi_new += PHI_COUPLING * (R - phi)

    norm = np.trace(phi_new.conj().T @ phi_new).real
    phi_new += (MU2 * phi_new - LAMBDA * norm * phi_new)

    return phi_new

# ============================================================
# EVOLVE STATES
# ============================================================

def evolve(states, phi, A):

    new_states = np.zeros_like(states)

    for i in range(N):

        si = states[i]
        total = np.zeros(DIM, dtype=complex)

        for j in range(N):
            if i == j:
                continue

            sj = states[j]

            R = relation(si, sj, phi, i, j)
            transported = gauge_U(i, j) * sj

            total += R * (transported - si)

        total += NOISE * (np.random.randn(DIM) + 1j * np.random.randn(DIM))

        si_new = si + ETA * total
        si_new /= np.linalg.norm(si_new)

        new_states[i] = si_new

    return new_states

# ============================================================
# MASS
# ============================================================

def measure_mass(phi):
    eigvals = np.linalg.eigvals(phi)
    return np.sort(np.real(eigvals))

# ============================================================
# RUN
# ============================================================

phi_history = []
mass_history = []

for t in range(STEPS):

    states = evolve(states, phi, A)
    phi = update_phi(states, phi)
    A = update_gauge(states, A)

    phi_history.append(np.linalg.norm(phi))
    mass_history.append(measure_mass(phi))

# ============================================================
# PLOT
# ============================================================

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.plot(phi_history)
plt.title("Higgs |phi| with gauge")

plt.subplot(1,2,2)
mass_history = np.array(mass_history)
plt.plot(mass_history[:,0], label="mode 1")
plt.plot(mass_history[:,1], label="mode 2")
plt.legend()
plt.title("Mass spectrum (gauge)")

plt.tight_layout()
plt.show()

# ============================================================
# OUTPUT
# ============================================================

print("\nFinal Higgs field:")
print(phi)

print("\nMass eigenvalues:")
print(measure_mass(phi))