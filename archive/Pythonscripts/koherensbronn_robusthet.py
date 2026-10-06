import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# Enkel toy-modell inspirert av CoreDynamics
# ------------------------------------------------------------
class CoreToyModel:
    def __init__(self, coupling_bias, noise_sensitivity, metabolic_efficiency=1.0):
        self.coupling_bias = coupling_bias
        self.noise_sensitivity = noise_sensitivity
        self.metabolic_efficiency = metabolic_efficiency

        self.coherence = 0.5
        self.energy = 0.5
        self.integral = 0.5

        self.dt = 0.1
        self.critical = 0.2

    def step(self, input_coherence=0.5, input_energy=0.5):
        C = (self.coherence - 0.5) * 2.0
        I = self.integral
        E = self.energy

        # Landau-lignende kontrollparameter
        alpha = (E - self.critical) * 2.0

        # Reaksjon + diffusjon
        reaction = (alpha * C) - (C ** 3)
        coupling = (0.3 + self.coupling_bias) * (1.0 - 0.2 * I)
        diffusion = coupling * ((input_coherence - 0.5) * 2.0 - C)

        noise = np.random.uniform(-0.1, 0.1) * self.noise_sensitivity

        dC = (reaction + diffusion + noise) * self.dt
        C += dC

        self.coherence = np.clip((C / 2.0) + 0.5, 0.0, 1.0)

        # enkel energibalanse
        intake = input_energy * self.coherence * self.metabolic_efficiency * 0.2
        expense = 0.02 + abs(dC) * 0.1
        self.energy = np.clip(self.energy + intake - expense, 0.0, 1.0)

        self.integral = 0.98 * self.integral + 0.02 * self.coherence


# ------------------------------------------------------------
# Robusthetsmåling: hvor raskt returnerer systemet etter støt?
# ------------------------------------------------------------
def coherence_well_depth(coupling_bias, noise_sensitivity, trials=5):
    depths = []

    for _ in range(trials):
        model = CoreToyModel(coupling_bias, noise_sensitivity)

        # la systemet stabilisere seg
        for _ in range(200):
            model.step(0.5, 0.5)

        baseline = model.coherence

        # gi et lite “spark”
        model.coherence = np.clip(baseline + np.random.uniform(-0.1, 0.1), 0, 1)

        # mål hvor raskt den vender tilbake
        recovery = []
        for _ in range(100):
            model.step(0.5, 0.5)
            recovery.append(abs(model.coherence - baseline))

        # brønndybde ~ hvor raskt avvik dør ut
        depth = -np.mean(recovery)
        depths.append(depth)

    return np.mean(depths)


# ------------------------------------------------------------
# Parameter-søk
# ------------------------------------------------------------
def find_wells(grid=40):
    coupling_range = np.linspace(-0.2, 0.2, grid)
    noise_range = np.linspace(0.5, 1.5, grid)

    wells = np.zeros((grid, grid))

    for i, cb in enumerate(coupling_range):
        for j, ns in enumerate(noise_range):
            wells[j, i] = coherence_well_depth(cb, ns)

    return coupling_range, noise_range, wells


# ------------------------------------------------------------
# Kjør og visualiser
# ------------------------------------------------------------
if __name__ == "__main__":
    cb, ns, wells = find_wells(40)

    plt.figure(figsize=(8, 6))
    plt.imshow(
        wells,
        origin="lower",
        extent=[cb.min(), cb.max(), ns.min(), ns.max()],
        aspect="auto",
        cmap="viridis"
    )
    plt.colorbar(label="Brønndybde (robust attractor)")
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")
    plt.title("Koherens-brønner i parameterrommet (robusthetsmål)")
    plt.show()