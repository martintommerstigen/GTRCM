# Relasjonering_break_model.py

import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# SYSTEMS
# -------------------------------

n = 400
x = np.linspace(0, 10, n)

def generate_systems(x):
    systems = []

    # Chaos
    chaos = np.zeros(len(x))
    r = 3.9
    chaos[0] = 0.5
    for i in range(1, len(x)):
        chaos[i] = r * chaos[i-1] * (1 - chaos[i-1])
    systems.append((chaos, "Chaos"))

    # Discontinuous
    step = np.where(x < 5, 1.0, 3.0)
    spikes = step.astype(float)
    spikes[::15] += np.random.uniform(-5, 5, len(spikes[::15]))
    systems.append((spikes, "Discontinuous"))

    # Random walk
    rw = np.cumsum(np.random.normal(0, 1, len(x)))
    systems.append((rw, "RandomWalk"))

    # Noise
    noise = np.random.normal(0, 1, len(x))
    systems.append((noise, "Noise"))

    return systems

systems = generate_systems(x)

# -------------------------------
# CRAZY MEASUREMENTS
# -------------------------------

def coherence_variant(x, mode):
    if mode == 0:
        return 1 / (1 + x)
    elif mode == 1:
        return np.exp(-x)
    elif mode == 2:
        return 1 / (1 + x**2)
    elif mode == 3:
        return np.sin(x) * 0.5 + 0.5  # oscillating coherence

def heavy_noise(size):
    # heavy-tailed (Cauchy-like)
    return np.random.standard_cauchy(size)

def local(true, x):
    mode = np.random.randint(0, 4)
    c = coherence_variant(x, mode)

    noise = heavy_noise(len(x)) * (1/(c+1e-3))
    return true + noise

def global_(true, x):
    mode = np.random.randint(0, 4)
    c = coherence_variant(x, mode)

    # nonlinear + chaotic distortion
    distortion = 1 + 0.5*np.sin(true) + 0.3*(1-c)**2

    noise = heavy_noise(len(x)) * (2/(c+1e-3))

    return true * distortion + noise

# -------------------------------
# PIPELINE
# -------------------------------

def pipeline(true, x):
    l = local(true, x)
    g = global_(true, x)
    return (g - true) - (l - true)

# -------------------------------
# ALIGNMENT
# -------------------------------

def align(a, b):
    scale = np.std(b) / (np.std(a) + 1e-8)
    shift = np.mean(b) - scale * np.mean(a)
    return scale, shift

# -------------------------------
# RUN
# -------------------------------

runs = 100
results = {name: [] for _, name in systems}

for _ in range(runs):

    curves = {}
    for true, name in systems:
        curves[name] = pipeline(true, x)

    ref = curves["Chaos"]

    for name in curves:
        a, b = align(curves[name], ref)
        results[name].append((a, b))

# -------------------------------
# ANALYSIS
# -------------------------------

print("\n--- BREAK TEST ---")

for name in results:
    params = np.array(results[name])
    a_vals = params[:, 0]
    b_vals = params[:, 1]

    print(f"\n{name}")
    print(f"a mean: {np.mean(a_vals):.3f} | std: {np.std(a_vals):.3f}")
    print(f"b mean: {np.mean(b_vals):.3f} | std: {np.std(b_vals):.3f}")

# -------------------------------
# VISUALIZATION
# -------------------------------

plt.figure(figsize=(10,5))

for name in results:
    params = np.array(results[name])
    plt.scatter(params[:,0], params[:,1], label=name, alpha=0.5)

plt.xlabel("Scale (a)")
plt.ylabel("Shift (b)")
plt.title("BREAK TEST – Parameter space")
plt.legend()
plt.grid()

plt.show()