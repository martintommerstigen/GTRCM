# GTRCM_structure_emergence.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CONFIG
# -------------------------------

N = 200                 # number of nodes
DIM = 3                 # tensor dimension (small for visualization)
STEPS = 300

alpha = 0.1             # interaction strength
beta = 0.05             # dissipation

# -------------------------------
# INIT: RANDOM (Base0-like)
# -------------------------------

def random_tensor():
    T = np.random.normal(0, 1, (DIM, DIM))
    T = 0.5 * (T + T.T)           # symmetric
    T -= np.trace(T)/DIM * np.eye(DIM)  # traceless
    return T

T = np.array([random_tensor() for _ in range(N)])

# simple 1D ring topology (local interactions)
neighbors = [(i, (i-1)%N) for i in range(N)] + [(i, (i+1)%N) for i in range(N)]

# -------------------------------
# METRICS
# -------------------------------

def tensor_norm(T):
    return np.sqrt(np.sum(T*T))

def coherence(Ti, Tj):
    ni = tensor_norm(Ti)
    nj = tensor_norm(Tj)
    if ni < 1e-8 or nj < 1e-8:
        return 0
    return np.trace(Ti @ Tj) / (ni * nj)

def global_coherence(T):
    total = 0
    count = 0
    for i in range(N):
        for j in range(i+1, N):
            total += coherence(T[i], T[j])
            count += 1
    return total / count

def energy(T):
    E = 0
    for i,j in neighbors:
        E += np.sum((T[i] - T[j])**2)
    return E

# -------------------------------
# DYNAMICS
# -------------------------------

coh_history = []
energy_history = []

for step in range(STEPS):

    new_T = T.copy()

    for i in range(N):

        interaction = np.zeros((DIM, DIM))
        coh_sum = 0
        count = 0

        for j in [(i-1)%N, (i+1)%N]:

            Tij = alpha * (T[j] - T[i])
            interaction += Tij

            coh_sum += coherence(T[i], T[j])
            count += 1

        Ci = coh_sum / count if count > 0 else 0

        # update rule
        new_T[i] = T[i] + interaction - beta * (1 - Ci) * T[i]

        # enforce symmetry + traceless again
        new_T[i] = 0.5 * (new_T[i] + new_T[i].T)
        new_T[i] -= np.trace(new_T[i])/DIM * np.eye(DIM)

    T = new_T

    coh_history.append(global_coherence(T))
    energy_history.append(energy(T))

# -------------------------------
# VISUALIZATION
# -------------------------------

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.plot(coh_history)
plt.title("Global Coherence")
plt.xlabel("Step")

plt.subplot(1,2,2)
plt.plot(energy_history)
plt.title("Energy (misalignment)")
plt.xlabel("Step")

plt.tight_layout()
plt.show()

# -------------------------------
# FINAL STATE SNAPSHOT
# -------------------------------

# project tensor to scalar for visualization
projection = [np.trace(T[i] @ T[i]) for i in range(N)]

plt.figure(figsize=(8,3))
plt.plot(projection)
plt.title("Final Structure (node projection)")
plt.xlabel("Node index")
plt.show()