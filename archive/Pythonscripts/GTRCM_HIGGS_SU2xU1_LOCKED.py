# ============================================================
# GTRCM_HIGGS_SU2xU1_LOCKED.py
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

GAUGE_COUPLING_SU2 = 0.05
GAUGE_COUPLING_U1  = 0.03

LOCK_STRENGTH = 0.1   # 🔥 NY!

NOISE = 0.01

MU2 = 1.0
LAMBDA = 1.0

g  = 1.0
gp = 0.5

# ============================================================
# PAULI MATRICES
# ============================================================

sigma_x = np.array([[0,1],[1,0]], dtype=complex)
sigma_y = np.array([[0,-1j],[1j,0]], dtype=complex)
sigma_z = np.array([[1,0],[0,-1]], dtype=complex)

# ============================================================
# STATES
# ============================================================

def random_state():
    s = np.random.randn(DIM) + 1j * np.random.randn(DIM)
    return s / np.linalg.norm(s)

states = np.array([random_state() for _ in range(N)])

# ============================================================
# HIGGS
# ============================================================

phi = np.zeros((DIM, DIM), dtype=complex)

# ============================================================
# GAUGE
# ============================================================

A = np.random.randn(N, N, 3) * 0.01
B = np.random.randn(N, N) * 0.01

# ============================================================
# SU(2)
# ============================================================

def su2_U(i, j):
    theta = A[i, j]

    H = theta[0]*sigma_x + theta[1]*sigma_y + theta[2]*sigma_z

    norm = np.linalg.norm(theta) + 1e-8

    return (
        np.cos(g * norm) * np.eye(2)
        - 1j * np.sin(g * norm)/norm * H
    )

def u1_U(i, j):
    return np.exp(-1j * gp * B[i, j])

def total_U(i, j):
    return su2_U(i, j) @ (u1_U(i, j) * np.eye(2))

# ============================================================
# 🔥 HIGGS RETNING (NY)
# ============================================================

def higgs_direction(phi):
    eigvals, eigvecs = np.linalg.eig(phi)
    idx = np.argmax(np.real(eigvals))
    return eigvecs[:, idx]

# ============================================================
# 🔥 GAUGE LOCKING (NY)
# ============================================================

def gauge_locking(A, phi):

    direction = higgs_direction(phi)

    # map retning → SU(2)-generator komponenter
    x = np.real(np.vdot(direction, sigma_x @ direction))
    y = np.real(np.vdot(direction, sigma_y @ direction))
    z = np.real(np.vdot(direction, sigma_z @ direction))

    target = np.array([x, y, z])

    for i in range(N):
        for j in range(i+1, N):

            # 🔥 trekk gauge mot Higgs-retning
            A[i, j] += LOCK_STRENGTH * (target - A[i, j])
            A[j, i] = -A[i, j]

    return A

# ============================================================
# RELATION
# ============================================================

def relation(si, sj, phi, i, j):
    transported = total_U(i, j) @ sj
    return np.vdot(si, phi @ transported)

# ============================================================
# UPDATE GAUGE
# ============================================================

def update_gauge(states, A, B):

    for i in range(N):
        for j in range(i+1, N):

            overlap = np.vdot(states[i], states[j])

            delta = np.array([
                np.imag(overlap),
                np.real(overlap),
                np.imag(overlap * 1j)
            ])

            A[i, j] += GAUGE_COUPLING_SU2 * delta
            A[j, i] = -A[i, j]

            phase = np.angle(overlap)
            B[i, j] += GAUGE_COUPLING_U1 * phase
            B[j, i] = -B[i, j]

    # 🔥 APPLY LOCKING
    A = gauge_locking(A, phi)

    return A, B

# ============================================================
# HIGGS UPDATE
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
# EVOLVE
# ============================================================

def evolve(states, phi, A, B):

    new_states = np.zeros_like(states)

    for i in range(N):

        si = states[i]
        total = np.zeros(DIM, dtype=complex)

        for j in range(N):
            if i == j:
                continue

            sj = states[j]

            U = total_U(i, j)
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

    states = evolve(states, phi, A, B)
    phi = update_phi(states, phi)
    A, B = update_gauge(states, A, B)

    phi_history.append(np.linalg.norm(phi))
    mass_history.append(measure_mass(phi))

# ============================================================
# PLOT
# ============================================================

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.plot(phi_history)
plt.title("Higgs |phi| (LOCKED)")

plt.subplot(1,2,2)
mass_history = np.array(mass_history)
plt.plot(mass_history[:,0], label="mode 1")
plt.plot(mass_history[:,1], label="mode 2")
plt.legend()
plt.title("Mass spectrum (LOCKED)")

plt.tight_layout()
plt.show()

# ============================================================
# OUTPUT
# ============================================================

print("\nFinal Higgs field:")
print(phi)

print("\nMass eigenvalues:")
print(measure_mass(phi))