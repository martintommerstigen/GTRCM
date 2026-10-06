import numpy as np
import matplotlib.pyplot as plt

np.random.seed(4)

N = 64
STEPS = 200

def init_mode(k):
    f = np.zeros(N, dtype=complex)
    f[k] = 1.0 + 0j
    return np.fft.ifft(f)

def evolve(f):
    new_f = f.copy()

    for i in range(N):
        interaction = 0j

        for j in range(N):
            if i == j:
                continue

            interaction += 1j * (f[j] - f[i])

        new_f[i] += 0.01 * interaction

    new_f = new_f / np.linalg.norm(new_f)

    return new_f

def measure(f):
    return np.abs(f)**2

# ============================================
# TO MODER + FASE
# ============================================

f1 = init_mode(5)
f2 = init_mode(10)

phi = np.pi / 2  # 🔥 test ulike verdier

psi = (f1 + np.exp(1j * phi) * f2) / np.sqrt(2)

results = []

for _ in range(STEPS):
    psi = evolve(psi)
    results.append(measure(psi))

results = np.array(results)

plt.imshow(results.T, aspect='auto')
plt.colorbar(label="Probability")
plt.xlabel("Time")
plt.ylabel("Position")
plt.title(f"Interference Pattern (phi={phi:.2f})")
plt.show()