# GTRCM_memory_metric.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CONFIG
# -------------------------------

N = 500
DIM = 3
STEPS = 300

alpha = 0.1
beta = 0.05
gamma = 0.3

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

def local_coherence(i, T):
    return 0.5 * (
        coherence(T[i], T[(i-1)%N]) +
        coherence(T[i], T[(i+1)%N])
    )

# -------------------------------
# MEMORY TRACKING
# -------------------------------

# lagrer hvor mye hver node endrer seg over tid
change_history = []
coherence_history = []

# lagrer "tilstandssignatur"
state_signature_prev = None
memory_score = []

for step in range(STEPS):

    new_T = T.copy()
    step_changes = []
    step_coherence = []

    for i in range(N):

        Ci = local_coherence(i, T)

        interaction = (
            alpha * (T[(i-1)%N] - T[i]) +
            alpha * (T[(i+1)%N] - T[i])
        )

        selection = gamma * Ci * T[i]

        new_T[i] = T[i] + interaction + selection - beta * (1 - Ci) * T[i]

        # enforce constraints
        new_T[i] = 0.5 * (new_T[i] + new_T[i].T)
        new_T[i] -= np.trace(new_T[i])/DIM * np.eye(DIM)

        # endring per node
        delta = tensor_norm(new_T[i] - T[i])
        step_changes.append(delta)
        step_coherence.append(Ci)

    T = new_T

    change_history.append(np.mean(step_changes))
    coherence_history.append(np.mean(step_coherence))

    # -------------------------------
    # MEMORY METRIC
    # -------------------------------

    # signatur = sortert norm av alle tensorer
    signature = np.sort([tensor_norm(t) for t in T])

    if state_signature_prev is not None:
        diff = np.mean(np.abs(signature - state_signature_prev))
        memory_score.append(1 / (1 + diff))  # høy = stabil
    else:
        memory_score.append(0)

    state_signature_prev = signature

# -------------------------------
# VISUALIZATION
# -------------------------------

plt.figure(figsize=(12,4))

plt.subplot(1,3,1)
plt.plot(change_history)
plt.title("Average Change (Δ state)")

plt.subplot(1,3,2)
plt.plot(coherence_history)
plt.title("Global Coherence")

plt.subplot(1,3,3)
plt.plot(memory_score)
plt.title("Memory Score")

plt.tight_layout()
plt.show()

# -------------------------------
# RESULT
# -------------------------------

print("\n--- MEMORY METRIC TEST ---\n")

print(f"Final memory score: {memory_score[-1]:.4f}")
print(f"Average change: {np.mean(change_history):.4f}")
print(f"Final coherence: {coherence_history[-1]:.4f}")

# deteksjon av "knusing" (plutselige hopp)
jumps = np.sum(np.array(change_history) > np.mean(change_history)*3)

print(f"Number of structural jumps: {jumps}")

if memory_score[-1] > 0.9 and jumps < 5:
    print("✔ Solid-like memory (stable structure)")
elif jumps > 10:
    print("⚡ Fragmentation / restructuring regime")
else:
    print("⚖ Metastable memory (dynamic persistence)")