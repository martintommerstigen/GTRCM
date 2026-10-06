# GTRCM_black_hole_test.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CONFIG
# -------------------------------

N = 200
DIM = 3
STEPS = 400

alpha = 0.1
beta = 0.05

gamma = 0.3   # selection strength

# 🔥 KRITISK: lock threshold
LOCK_THRESHOLD = 0.85
LOCK_STRENGTH = 5.0

# -------------------------------
# INIT
# -------------------------------

def random_tensor():
    T = np.random.normal(0, 1, (DIM, DIM))
    T = 0.5 * (T + T.T)
    T -= np.trace(T)/DIM * np.eye(DIM)
    return T

T = np.array([random_tensor() for _ in range(N)])

locked = np.zeros(N, dtype=bool)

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

def local_coherence(i, T):
    vals = []
    for j in [(i-1)%N, (i+1)%N]:
        vals.append(coherence(T[i], T[j]))
    return np.mean(vals)

def locked_fraction(locked):
    return np.sum(locked) / len(locked)

# -------------------------------
# DYNAMICS
# -------------------------------

lock_history = []
coh_history = []

for step in range(STEPS):

    new_T = T.copy()

    for i in range(N):

        Ci = local_coherence(i, T)

        # 🔴 LOCK CONDITION
        if Ci > LOCK_THRESHOLD:
            locked[i] = True

        if locked[i]:
            # 🔥 irreversibel attractor (black hole)
            new_T[i] = LOCK_STRENGTH * T[i]
        else:
            interaction = np.zeros((DIM, DIM))

            for j in [(i-1)%N, (i+1)%N]:
                interaction += alpha * (T[j] - T[i])

            selection = gamma * Ci * T[i]

            new_T[i] = T[i] + interaction + selection - beta * (1 - Ci) * T[i]

        # enforce constraints
        new_T[i] = 0.5 * (new_T[i] + new_T[i].T)
        new_T[i] -= np.trace(new_T[i])/DIM * np.eye(DIM)

    T = new_T

    # metrics
    coh_vals = []
    for i in range(N):
        for j in range(i+1, N):
            coh_vals.append(coherence(T[i], T[j]))

    coh_history.append(np.mean(coh_vals))
    lock_history.append(locked_fraction(locked))

# -------------------------------
# VISUALIZATION
# -------------------------------

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.plot(coh_history)
plt.title("Global Coherence")

plt.subplot(1,2,2)
plt.plot(lock_history)
plt.title("Locked Fraction (Black Holes)")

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

print("\n--- BLACK HOLE TEST ---\n")
print(f"Final coherence : {coh_history[-1]:.4f}")
print(f"Locked fraction : {lock_history[-1]:.4f}")

if lock_history[-1] > 0.3:
    print("✔ IRREVERSIBLE ATTRACTORS FORMED")
else:
    print("✖ NO TRUE COLLAPSE")