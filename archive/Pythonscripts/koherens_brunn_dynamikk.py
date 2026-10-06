import numpy as np
import matplotlib.pyplot as plt

class CoreToyModel:
    def __init__(self, coupling_bias=0.0, noise_sensitivity=1.0):
        self.coupling_bias = coupling_bias
        self.noise_sensitivity = noise_sensitivity

        self.C = 0.5   # coherence
        self.E = 0.5   # energy
        self.R = 0.5   # reservoir

    def step(self, dt=0.05):
        # Ikke-lineær "potensialbrønn" for koherens
        # Gir flere mulige stabile nivåer
        potential_force = - (self.C**3 - 0.6 * self.C)

        # Miljøkobling + støy
        coupling = self.coupling_bias * (1.0 - abs(self.C))
        noise = self.noise_sensitivity * (np.random.randn() * 0.02)

        dC = potential_force + coupling + noise

        # Energidynamikk koblet til koherens
        intake = max(0.0, self.C) * 0.3
        expense = 0.15 + 0.25 * abs(self.C)
        dE = intake - expense

        # Reservoar lades av overskudd, tappes ellers
        dR = 0.2 * max(0.0, dE) - 0.1 * (1.0 - self.C)

        self.C += dC * dt
        self.E += dE * dt
        self.R += dR * dt

        # Begrensninger for stabil numerikk
        self.C = np.clip(self.C, -1.0, 1.0)
        self.E = np.clip(self.E, -1.0, 1.0)
        self.R = np.clip(self.R, -1.0, 1.5)

    def run(self, steps=2000):
        Cs = []
        for _ in range(steps):
            self.step()
            Cs.append(self.C)
        return np.array(Cs)


def find_coherence_wells(bias_range, noise_range):
    mean_C = np.zeros((len(noise_range), len(bias_range)))
    var_C = np.zeros_like(mean_C)

    for i, noise in enumerate(noise_range):
        for j, bias in enumerate(bias_range):
            model = CoreToyModel(
                coupling_bias=bias,
                noise_sensitivity=noise
            )
            Cs = model.run()

            # Bruk siste del av tidsserien (tiltrekker)
            tail = Cs[-500:]
            mean_C[i, j] = np.mean(tail)
            var_C[i, j] = np.var(tail)

    return mean_C, var_C


if __name__ == "__main__":
    bias_range = np.linspace(-0.2, 0.2, 40)
    noise_range = np.linspace(0.5, 1.5, 40)

    mean_C, var_C = find_coherence_wells(bias_range, noise_range)

    np.save("mean_coherence.npy", mean_C)
    np.save("var_coherence.npy", var_C)

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.title("Middel-koherens (attractor-nivå)")
    plt.imshow(mean_C, origin="lower",
               extent=[bias_range[0], bias_range[-1],
                       noise_range[0], noise_range[-1]],
               aspect="auto")
    plt.colorbar(label="Mean C")
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")

    plt.subplot(1, 2, 2)
    plt.title("Robusthet (lav varians = dyp brønn)")
    plt.imshow(var_C, origin="lower",
               extent=[bias_range[0], bias_range[-1],
                       noise_range[0], noise_range[-1]],
               aspect="auto")
    plt.colorbar(label="Var(C)")
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")

    plt.tight_layout()
    plt.show()