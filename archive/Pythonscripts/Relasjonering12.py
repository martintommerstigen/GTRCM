import numpy as np
import matplotlib.pyplot as plt

np.random.seed(42)

# -------------------------------
# CORE
# -------------------------------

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

# -------------------------------
# SYSTEMS
# -------------------------------

def H(z):
    return 70*np.sqrt(0.3*(1+z)**3 + 0.7)

z1 = np.linspace(0.01,2,300)
true1 = H(z1)

z2 = np.linspace(0,10,300)
true2 = np.sin(z2)+0.5*np.cos(2*z2)

z3 = np.linspace(0,20,300)
true3 = np.sin(z3)*np.cos(z3*0.5)

systems = [(z1,true1,"Cosmo"), (z2,true2,"Signal"), (z3,true3,"Field")]

ratios = []
names = []

# -------------------------------
# GENERATE RATIOS
# -------------------------------

for z,true,name in systems:
    local = local_measurement(true,z)
    global_ = global_measurement(true,z)

    res_l = local - true
    res_g = global_ - true

    var_l = rolling_var(res_l)
    var_g = rolling_var(res_g)

    ratio = var_g / (var_l + 1e-8)

    ratios.append(ratio)
    names.append(name)

# -------------------------------
# POWER LAW TEST
# -------------------------------

def power_law_fit(data):
    data = data[data > 0]
    logx = np.log(data)

    hist, bins = np.histogram(logx, bins=30)
    centers = (bins[:-1] + bins[1:]) / 2

    slope = np.polyfit(centers, np.log(hist+1), 1)[0]
    return slope

# -------------------------------
# PLOTTING
# -------------------------------

plt.figure(figsize=(10,4))

alphas = []

for i, (r, name) in enumerate(zip(ratios, names)):
    plt.subplot(1,3,i+1)
    plt.hist(r, bins=30)
    plt.title(name)

    alpha = power_law_fit(r)
    alphas.append(alpha)

plt.tight_layout()
plt.show()

# -------------------------------
# RESULTS
# -------------------------------

print("\n--- STRUCTURE INVARIANT TEST ---")
print("Power-law slopes:", alphas)
print("Spread:", np.std(alphas))

if np.std(alphas) < 0.2:
    print("✔ Possible invariant structure")
else:
    print("❌ No invariant structure")