import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# ----------------------------------
# CORE
# ----------------------------------

def coherence(x):
    return 1.0 / (1.0 + 1.5 * x)

def local_measurement(true, x):
    coh = coherence(x)
    noise = np.random.normal(0, 1/coh, len(x))
    return true + noise

def global_measurement(true, x):
    coh = coherence(x)
    distortion = 1 + 0.2*(1-coh)**2
    noise = np.random.normal(0, 1.5/coh, len(x))
    return true*distortion + noise

def rolling_var(y, w=10):
    return np.array([np.var(y[max(0,i-w):i+1]) for i in range(len(y))])

# ----------------------------------
# SYSTEMS
# ----------------------------------

def H(z):
    return 70*np.sqrt(0.3*(1+z)**3 + 0.7)

z1 = np.linspace(0.01,2,300)
true1 = H(z1)

z2 = np.linspace(0,10,300)
true2 = np.sin(z2)+0.5*np.cos(2*z2)

z3 = np.linspace(0,20,300)
true3 = np.sin(z3)*np.cos(z3*0.5)

systems = [(z1,true1,"Cosmo"), (z2,true2,"Signal"), (z3,true3,"Field")]

# ----------------------------------
# ANALYSIS
# ----------------------------------

results = []

plt.figure(figsize=(12,10))

for i,(z,true,name) in enumerate(systems):

    local = local_measurement(true,z)
    global_ = global_measurement(true,z)

    res_l = local - true
    res_g = global_ - true

    var_l = rolling_var(res_l)
    var_g = rolling_var(res_g)

    # --- INVARIANT 1: RATIO ---
    ratio = var_g / (var_l + 1e-8)

    # --- INVARIANT 2: POWER LAW ---
    logz = np.log(z + 1e-5)
    logv_l = np.log(var_l + 1e-5)
    logv_g = np.log(var_g + 1e-5)

    alpha_l = np.polyfit(logz, logv_l, 1)[0]
    alpha_g = np.polyfit(logz, logv_g, 1)[0]

    # --- INVARIANT 3: NORMALIZED ---
    norm_l = var_l / (np.abs(true)+1e-5)
    norm_g = var_g / (np.abs(true)+1e-5)

    results.append({
        "name": name,
        "ratio_mean": np.mean(ratio),
        "ratio_std": np.std(ratio),
        "alpha_local": alpha_l,
        "alpha_global": alpha_g,
        "norm_diff": np.mean(norm_g - norm_l)
    })

    # plot ratio
    plt.subplot(3,1,i+1)
    plt.plot(z, ratio)
    plt.title(f"{name} – Variance ratio (Global/Local)")
    plt.grid(alpha=0.3)

plt.tight_layout()
plt.show()

# ----------------------------------
# PRINT RESULTS
# ----------------------------------

print("\n--- INVARIANT TEST ---\n")

for r in results:
    print(f"{r['name']}:")
    print(f"  Ratio mean: {r['ratio_mean']:.3f} ± {r['ratio_std']:.3f}")
    print(f"  Alpha local/global: {r['alpha_local']:.3f} / {r['alpha_global']:.3f}")
    print(f"  Normalized diff: {r['norm_diff']:.3f}")
    print()

# ----------------------------------
# CROSS-SYSTEM CONSISTENCY
# ----------------------------------

alphas = [ (r['alpha_local'], r['alpha_global']) for r in results ]

alpha_spread = np.std([a for pair in alphas for a in pair])

print("Alpha spread across systems:", alpha_spread)

if alpha_spread < 0.2:
    print("✔ POSSIBLE INVARIANT SCALING LAW")
else:
    print("❌ No invariant scaling")