import numpy as np
import matplotlib.pyplot as plt

np.random.seed(2)

N = 64
STEPS = 200

# ============================================
# INIT
# ============================================

def init_field():
    f = np.random.randn(N)
    return f / np.linalg.norm(f)

# ============================================
# RELATIONAL DYNAMICS (samme stil)
# ============================================

def evolve(f):
    new_f = f.copy()

    for i in range(N):
        interaction = 0.0

        for j in range(N):
            if i == j:
                continue

            interaction += (f[j] - f[i])

        new_f[i] += 0.01 * interaction

    return new_f

# ============================================
# FOURIER BASIS (global sinus)
# ============================================

def project_modes(f):
    F = np.fft.fft(f)
    power = np.abs(F)**2
    return power / np.sum(power)

# ============================================
# RUN
# ============================================

f = init_field()

mode_history = []

for _ in range(STEPS):
    f = evolve(f)
    modes = project_modes(f)
    mode_history.append(modes)

mode_history = np.array(mode_history)

# ============================================
# VISUALIZE
# ============================================

plt.imshow(mode_history.T, aspect='auto', cmap='viridis')
plt.colorbar(label="Mode Power")
plt.xlabel("Time")
plt.ylabel("Frequency Mode")
plt.title("Mode Stability Over Time")
plt.show()

# ============================================
# PRINT DOMINANT MODES
# ============================================

avg_modes = np.mean(mode_history, axis=0)

print("\n--- MODE ANALYSIS ---\n")
for i, val in enumerate(avg_modes[:10]):
    print(f"Mode {i}: {val:.4f}")