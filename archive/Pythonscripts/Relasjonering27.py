# GTRCM_scale_test.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CONFIG
# -------------------------------

N = 2000          # 🔥 SKALERING (endre til 5000 / 10000 senere)
DIM = 3
STEPS = 300

alpha = 0.1
beta = 0.05
gamma = 0.3

LOCK_THRESHOLD = 0.85
LOCK_STRENGTH = 3.0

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
    return 0.5 * (
        coherence(T[i], T[(i-1)%N]) +
        coherence(T[i], T[(i+1)%N])
    )

def locked_fraction():
    return np.sum(locked) / N

def cluster_sizes():
    visited = np.zeros(N, dtype=bool)
    sizes = []

    for i in range(N):
        if not visited[i]:
            stack = [i]
            size = 0

            while stack:
                node = stack.pop()
                if visited[node]:
                    continue

                visited[node] = True
                size += 1

                for nb in [(node-1)%N, (node+1)%N]:
                    if locked[nb] and not visited[nb]:
                        stack.append(nb)

            sizes.append(size)

    return sizes

# -------------------------------
# DYNAMICS
# -------------------------------

lock_history = []
largest_cluster_history = []

for step in range(STEPS):

    new_T = T.copy()

    for i in range(N):

        Ci = local_coherence(i, T)

        # lock condition
        if Ci > LOCK_THRESHOLD:
            locked[i] = True

        if locked[i]:
            # 🔥 saturating lock (stable)
            norm = tensor_norm(T[i])
            if norm > 1:
                new_T[i] = T[i] / norm
            else:
                new_T[i] = T[i] * (1 + LOCK_STRENGTH * Ci)

        else:
            interaction = (
                alpha * (T[(i-1)%N] - T[i]) +
                alpha * (T[(i+1)%N] - T[i])
            )

            selection = gamma * Ci * T[i]

            new_T[i] = T[i] + interaction + selection - beta * (1 - Ci) * T[i]

        # enforce constraints
        new_T[i] = 0.5 * (new_T[i] + new_T[i].T)
        new_T[i] -= np.trace(new_T[i])/DIM * np.eye(DIM)

    T = new_T

    # metrics
    lock_history.append(locked_fraction())

    sizes = cluster_sizes()
    largest_cluster_history.append(max(sizes) if sizes else 0)

# -------------------------------
# VISUALIZATION
# -------------------------------

plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.plot(lock_history)
plt.title("Locked Fraction")

plt.subplot(1,3,2)
plt.plot(largest_cluster_history)
plt.title("Largest Cluster Size")

plt.subplot(1,3,3)
plt.hist(cluster_sizes(), bins=30)
plt.title("Cluster Size Distribution")

plt.tight_layout()
plt.show()

# -------------------------------
# RESULT
# -------------------------------

sizes = cluster_sizes()

print("\n--- SCALE TEST ---\n")
print(f"N = {N}")
print(f"Locked fraction: {lock_history[-1]:.4f}")
print(f"Largest cluster: {max(sizes)}")
print(f"Number of clusters: {len(sizes)}")

if max(sizes) > 0.5 * N:
    print("⚠ One dominant structure")
elif len(sizes) > 10:
    print("✔ Many coexisting structures")
else:
    print("⚖ Mixed regime")