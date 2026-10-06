# GTRCM_attractor_dominance.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CONFIG
# -------------------------------

N = 200
DIM = 3
STEPS = 300

alpha = 0.1
beta = 0.05

# NY: seleksjonsstyrke (kritisk)
gamma = 0.2

# -------------------------------
# INIT
# -------------------------------

def random_tensor():
    T = np.random.normal(0, 1, (DIM, DIM))
    T = 0.5 * (T + T.T)
    T -= np.trace(T)/DIM * np.eye(DIM)
    return T

T = np.array([random_tensor() for _ in range(N)])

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
    vals = []
    for i in range(N):
        for j in range(i+1, N):
            vals.append(coherence(T[i], T[j]))
    return np.mean(vals)

# -------------------------------
# DOMINANCE METRIC
# -------------------------------

def dominance_measure(T):
    # Finn “mest representerte retning”
    projections = np.array([np.trace(T[i] @ T[i]) for i in range(N)])
    return np.max(projections) / (np.mean(projections) + 1e-8)

# -------------------------------
# DYNAMICS
# -------------------------------

coh_history = []
dom_history = []

for step in range(STEPS):

    new_T = T.copy()

    for i in range(N):

        interaction = np.zeros((DIM, DIM))
        coh_sum = 0
        count = 0

        neighbors = [(i-1)%N, (i+1)%N]

        for j in neighbors:

            interaction += alpha * (T[j] - T[i])

            coh_sum += coherence(T[i], T[j])
            count += 1

        Ci = coh_sum / count if count > 0 else 0

        # 🔥 KRITISK NY TERM: selektiv forsterkning
        selection = gamma * Ci * T[i]

        new_T[i] = T[i] + interaction + selection - beta * (1 - Ci) * T[i]

        # constraints
        new_T[i] = 0.5 * (new_T[i] + new_T[i].T)
        new_T[i] -= np.trace(new_T[i])/DIM * np.eye(DIM)

    T = new_T

    coh_history.append(global_coherence(T))
    dom_history.append(dominance_measure(T))

# -------------------------------
# VISUALIZATION
# -------------------------------

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.plot(coh_history)
plt.title("Global Coherence")

plt.subplot(1,2,2)
plt.plot(dom_history)
plt.title("Attractor Dominance")

plt.tight_layout()
plt.show()

# -------------------------------
# FINAL STATE
# -------------------------------

projection = [np.trace(T[i] @ T[i]) for i in range(N)]

plt.figure(figsize=(8,3))
plt.plot(projection)
plt.title("Final state projection")
plt.show()

# -------------------------------
# PRINT RESULT
# -------------------------------

print("\n--- ATTRACTOR DOMINANCE ---\n")
print(f"Final coherence : {coh_history[-1]:.4f}")
print(f"Dominance ratio : {dom_history[-1]:.4f}")

if dom_history[-1] > 2:
    print("✔ DOMINANT ATTRACTOR FORMED")
else:
    print("✖ NO DOMINANT ATTRACTOR")