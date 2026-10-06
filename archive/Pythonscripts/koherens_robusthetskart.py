import numpy as np
import matplotlib.pyplot as plt

class CoreToyModel:
    def __init__(self, coupling_bias=0.0, noise_sensitivity=1.0, seed=0):
        self.coupling_bias = coupling_bias
        self.noise_sensitivity = noise_sensitivity
        self.rng = np.random.default_rng(seed)

        self.C = 0.5
        self.E = 0.5
        self.R = 0.5

    def step(self):
        noise = self.rng.normal(0, 0.05 * self.noise_sensitivity)

        order = abs(self.C)
        vitality = (self.E / (self.E + 0.2)) * (order / (order + 0.2))

        resonance = np.clip(0.5 + self.coupling_bias + noise, 0.0, 1.0)

        harvest = resonance * vitality * (0.5 + 0.5 * order)
        intake = harvest * 0.4

        expense = (0.1 + 0.2 * self.E + 0.1 * (1 - order)) * (0.1 + 0.9 * vitality)

        self.R += intake - expense
        self.R = np.clip(self.R, 0.0, 1.5)

        self.E += 0.3 * (self.R - 0.5) + noise * 0.1
        self.E = np.clip(self.E, 0.0, 1.0)

        self.C += 0.2 * (self.E - 0.5) - 0.1 * noise
        self.C = np.clip(self.C, 0.0, 1.0)

        return self.C

def simulate(coupling_bias, noise_sensitivity, steps=2000, burn_in=500):
    model = CoreToyModel(coupling_bias, noise_sensitivity)
    cs = []

    for i in range(steps):
        c = model.step()
        if i > burn_in:
            cs.append(c)

    cs = np.array(cs)
    return np.mean(cs), np.var(cs)

def find_robust_wells():
    cb_vals = np.linspace(-0.2, 0.2, 40)
    ns_vals = np.linspace(0.5, 1.5, 40)

    mean_map = np.zeros((len(ns_vals), len(cb_vals)))
    var_map = np.zeros_like(mean_map)

    for i, ns in enumerate(ns_vals):
        for j, cb in enumerate(cb_vals):
            m, v = simulate(cb, ns)
            mean_map[i, j] = m
            var_map[i, j] = v

    return cb_vals, ns_vals, mean_map, var_map

if __name__ == "__main__":
    cb, ns, mean_map, var_map = find_robust_wells()

    plt.figure(figsize=(10,4))

    plt.subplot(1,2,1)
    plt.title("Middel-koherens")
    plt.imshow(mean_map, origin="lower", aspect="auto",
               extent=[cb.min(), cb.max(), ns.min(), ns.max()])
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")
    plt.colorbar(label="Mean C")

    plt.subplot(1,2,2)
    plt.title("Robusthetskart (lav varians = dyp brønn)")
    plt.imshow(var_map, origin="lower", aspect="auto",
               extent=[cb.min(), cb.max(), ns.min(), ns.max()])
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")
    plt.colorbar(label="Var(C)")

    plt.tight_layout()
    plt.show()