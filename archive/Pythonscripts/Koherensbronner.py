import numpy as np

def smoothstep(x, edge0, edge1):
    t = np.clip((x - edge0) / (edge1 - edge0 + 1e-9), 0.0, 1.0)
    return t * t * (3 - 2 * t)

class CoreToyModel:
    def __init__(self, coupling_bias=0.0, noise_sensitivity=1.0):
        self.C = 0.5   # coherence
        self.E = 0.5   # energy
        self.R = 0.5   # reservoir
        self.I = 0.5   # integral memory

        self.coupling_bias = coupling_bias
        self.noise_sensitivity = noise_sensitivity

        self.critical_threshold = -0.2
        self.metabolic_efficiency = 0.8

    def step(self, dt=0.05):
        # resonance between structure and environment
        env_signal = 0.7 + 0.2 * np.sin(self.I * 0.1)
        resonance = np.clip(self.C * env_signal + self.coupling_bias, 0.0, 1.0)

        # vitality depends on BOTH energy and order
        order = abs(self.C)
        vitality = smoothstep(self.E, 0.02, self.critical_threshold + 0.2) * \
                   smoothstep(order, 0.0, 0.2)

        # intake scaled by order
        harvest = resonance * vitality * self.metabolic_efficiency * (0.5 + 0.5 * order)
        intake = harvest * 0.4

        # costs
        adaptive_basal = 0.05 + 0.1 * self.R
        movement_cost = 0.02 * self.noise_sensitivity
        entropy_leak = 0.03 * (1.0 - order)
        structural_cost = 0.02 * order

        expense = (adaptive_basal + movement_cost + entropy_leak + structural_cost) * \
                  (0.1 + 0.9 * vitality)

        net_energy = intake - expense

        # dynamics
        self.E += net_energy * dt
        self.E = np.clip(self.E, -2.0, 2.0)

        self.R += (intake - 0.5 * expense) * dt
        self.R = np.clip(self.R, 0.0, 2.0)

        dC = 0.5 * resonance - 0.3 * (1.0 - vitality) - 0.1 * self.noise_sensitivity
        self.C += dC * dt
        self.C = np.clip(self.C, 0.0, 1.0)

        self.I += (self.C - 0.5) * dt

    def run(self, steps=2000):
        Cs = []
        for _ in range(steps):
            self.step()
            Cs.append(self.C)
        return np.array(Cs)

def find_coherence_wells():
    coupling_vals = np.linspace(-0.2, 0.2, 40)
    noise_vals = np.linspace(0.5, 1.5, 40)

    stability_map = np.zeros((len(noise_vals), len(coupling_vals)))

    for i, noise in enumerate(noise_vals):
        for j, coupling in enumerate(coupling_vals):
            model = CoreToyModel(coupling_bias=coupling, noise_sensitivity=noise)
            Cs = model.run()

            # measure attractor: mean coherence minus variance penalty
            mean_c = np.mean(Cs[-500:])
            var_c = np.var(Cs[-500:])
            stability = mean_c - 0.5 * var_c

            stability_map[i, j] = stability

    return coupling_vals, noise_vals, stability_map

if __name__ == "__main__":
    cb, ns, wells = find_coherence_wells()
    np.save("coherence_wells.npy", wells)
    print("Saved coherence well map to coherence_wells.npy")
