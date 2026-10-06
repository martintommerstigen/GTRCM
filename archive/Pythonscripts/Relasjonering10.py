import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ----------------------------------
# CORE IDEA: RELATIONAL FILTERING
# ----------------------------------

def coherence(x, scale=1.5):
    return 1.0 / (1.0 + scale * x)

def relational_measurement(true_signal, x, noise_scale=1.0, distortion_strength=0.2):
    coh = coherence(x)
    
    # "Global" filtering (low coherence)
    distortion = 1 + distortion_strength * (1 - coh)**2
    noise = np.random.normal(0, noise_scale * (1/coh), size=len(x))
    
    return true_signal * distortion + noise

def local_measurement(true_signal, x, noise_scale=1.0):
    coh = coherence(x)
    noise = np.random.normal(0, noise_scale * (1/coh), size=len(x))
    return true_signal + noise

# ----------------------------------
# ANALYSIS FUNCTIONS
# ----------------------------------

def residuals(measured, true):
    return measured - true

def rolling_variance(y, window=10):
    return np.array([
        np.var(y[max(0,i-window):i+1]) for i in range(len(y))
    ])

def autocorr(x):
    return np.correlate(x, x, mode='full')[len(x)-1:]

# ----------------------------------
# TEST 1: COSMOLOGY (H(z))
# ----------------------------------

def H_true(z):
    return 70 * np.sqrt(0.3 * (1+z)**3 + 0.7)

z = np.linspace(0.01, 2.0, 300)
true_cosmo = H_true(z)

local_cosmo = local_measurement(true_cosmo, z)
global_cosmo = relational_measurement(true_cosmo, z)

res_local_cosmo = residuals(local_cosmo, true_cosmo)
res_global_cosmo = residuals(global_cosmo, true_cosmo)

var_local_cosmo = rolling_variance(res_local_cosmo)
var_global_cosmo = rolling_variance(res_global_cosmo)

# ----------------------------------
# TEST 2: GENERIC SIGNAL
# ----------------------------------

x = np.linspace(0, 10, 300)
true_signal = np.sin(x) + 0.5*np.cos(2*x)

local_sig = local_measurement(true_signal, x)
global_sig = relational_measurement(true_signal, x)

res_local_sig = residuals(local_sig, true_signal)
res_global_sig = residuals(global_sig, true_signal)

var_local_sig = rolling_variance(res_local_sig)
var_global_sig = rolling_variance(res_global_sig)

# ----------------------------------
# TEST 3: CHAOTIC FIELD
# ----------------------------------

x2 = np.linspace(0, 20, 300)
true_field = np.sin(x2) * np.cos(x2*0.5)

local_field = local_measurement(true_field, x2)
global_field = relational_measurement(true_field, x2)

res_local_field = residuals(local_field, true_field)
res_global_field = residuals(global_field, true_field)

var_local_field = rolling_variance(res_local_field)
var_global_field = rolling_variance(res_global_field)

# ----------------------------------
# PLOTTING
# ----------------------------------

fig, axes = plt.subplots(3, 2, figsize=(12, 12))

# COSMO
axes[0,0].plot(z, res_local_cosmo, label="Local")
axes[0,0].plot(z, res_global_cosmo, label="Global")
axes[0,0].set_title("Cosmo residuals")
axes[0,0].legend()

axes[0,1].plot(z, var_local_cosmo, label="Local var")
axes[0,1].plot(z, var_global_cosmo, label="Global var")
axes[0,1].set_title("Cosmo variance structure")
axes[0,1].legend()

# GENERIC
axes[1,0].plot(x, res_local_sig)
axes[1,0].plot(x, res_global_sig)
axes[1,0].set_title("Signal residuals")

axes[1,1].plot(x, var_local_sig)
axes[1,1].plot(x, var_global_sig)
axes[1,1].set_title("Signal variance")

# CHAOTIC
axes[2,0].plot(x2, res_local_field)
axes[2,0].plot(x2, res_global_field)
axes[2,0].set_title("Field residuals")

axes[2,1].plot(x2, var_local_field)
axes[2,1].plot(x2, var_global_field)
axes[2,1].set_title("Field variance")

plt.tight_layout()
plt.show()

# ----------------------------------
# METRIC: UNIVERSAL STRUCTURE SCORE
# ----------------------------------

def structure_score(var_local, var_global):
    diff = var_global - var_local
    trend = np.polyfit(np.arange(len(diff)), diff, 1)[0]
    strength = np.mean(np.abs(diff))
    return strength, trend

scores = [
    structure_score(var_local_cosmo, var_global_cosmo),
    structure_score(var_local_sig, var_global_sig),
    structure_score(var_local_field, var_global_field)
]

print("\n--- UNIVERSAL TEST RESULTS ---")
for i, (s, t) in enumerate(scores):
    print(f"System {i+1}: strength={s:.4f}, trend={t:.6f}")

avg_strength = np.mean([s for s, _ in scores])
avg_trend = np.mean([t for _, t in scores])

print("\nAverage strength:", avg_strength)
print("Average trend:", avg_trend)

if avg_strength > 0.5 and avg_trend > 0:
    print("\n✔ UNIVERSAL RELATIONAL STRUCTURE DETECTED")
else:
    print("\n❌ No universal structure (model-dependent)")