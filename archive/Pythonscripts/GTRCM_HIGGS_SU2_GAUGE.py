# ============================================================
# GTRCM_HIGGS_SU2_GAUGE.py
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
GAUGE_COUPLING = 0.05
NOISE = 0.01

MU2 = 1.0
LAMBDA = 1.0

# ============================================================
# PAULI MATRICES
# ============================================================

sigma_x = np.array([[0,1],[1,0]], dtype=complex)
sigma_y = np.array([[0,-1j],[1j,0]], dtype=complex)
sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

pauli = [sigma_x, sigma_y, sigma_z]

# ============================================================
# INITIAL STATES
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
# SU(2) GAUGE FIELD (3 params per edge)
# ============================================================

A = np.random.randn(N, N, 3) * 0.01

def su2_U(i, j):
    theta = A[i, j]

    H = theta[0]*sigma_x + theta[1]*sigma_y + theta[2]*sigma_z

    # matrix exponential (2x2 exact)
    norm = np.linalg.norm(theta) + 1e-8
    U = (
        np.cos(norm) * np.eye(2)
        - 1j * np.sin(norm)/norm * H
    )

    return U

# ============================================================
# RELATION
# ============================================================

def relation(si, sj, phi, i, j):
    transported = su2_U(i, j) @ sj
    return np.vdot(si, phi @ transported)

# ============================================================
# UPDATE GAUGE
# ============================================================

def update_gauge(states, A):

    for i in range(N):
        for j in range(i+1, N):

            overlap = np.vdot(states[i], states[j])

            # bruk imaginær del som “retning”
            delta = np.array([
                np.imag(overlap),
                np.real(overlap),
                np.imag(overlap * 1j)
            ])

            A[i, j] += GAUGE_COUPLING * delta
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

            U = su2_U(i, j)
            transported = U @ sj

            R = relation(si, sj, phi, i, j)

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
plt.title("Higgs |phi| (SU2 gauge)")

plt.subplot(1,2,2)
mass_history = np.array(mass_history)
plt.plot(mass_history[:,0], label="mode 1")
plt.plot(mass_history[:,1], label="mode 2")
plt.legend()
plt.title("Mass spectrum (SU2)")

plt.tight_layout()
plt.show()

# ============================================================
# OUTPUT
# ============================================================

print("\nFinal Higgs field:")
print(phi)

print("\nMass eigenvalues:")
print(measure_mass(phi))