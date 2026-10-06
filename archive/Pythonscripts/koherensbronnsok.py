import numpy as np
import matplotlib.pyplot as plt

class CoreToyModel:
    """
    Minimal feltmodell inspirert av CoreDynamics.
    Målet er å studere stabile koherens-brønner (attraktorer)
    som funksjon av koblingsbias og støyfølsomhet.
    """

    def __init__(self, coupling_bias=0.0, noise_sensitivity=1.0):
        self.coupling_bias = coupling_bias
        self.noise_sensitivity = noise_sensitivity

        self.dt = 0.1
        self.critical_threshold = 0.2

    def step(self, C, E):
        """
        Ett tidssteg av en forenklet Landau–Ginzburg dynamikk.
        C: koherens i [-1, 1]
        E: energireserve i [0, 1]
        """

        # Kontrollparameter (mildere skalering)
        alpha = (E - self.critical_threshold) * 2.0

        # Reaksjonsterm (dobbel-brønn-potensial)
        reaction = (alpha * C) - (C ** 3)

        # Kobling mot miljø (her: nullpunkt, ren intern stabilitet)
        coupling = self.coupling_bias * (0.0 - C)

        # Termisk støy
        noise = self.noise_sensitivity * np.random.uniform(-0.05, 0.05)

        dC = (reaction + coupling + noise) * self.dt
        C_new = np.clip(C + dC, -1.0, 1.0)

        # Enkel energidynamikk: orden koster energi
        expense = 0.01 + 0.05 * (abs(C_new) ** 2)
        intake = 0.02 * (1.0 - abs(C_new))  # mer kaos → mer potensial for input
        E_new = np.clip(E + (intake - expense), 0.0, 1.0)

        return C_new, E_new

    def run(self, steps=2000):
        C = 0.0
        E = 0.5

        trajectory = []

        for _ in range(steps):
            C, E = self.step(C, E)
            trajectory.append(C)

        return np.array(trajectory)


def find_coherence_wells():
    """
    Skanner parameterrommet for å finne stabile koherens-brønner.
    Returnerer:
      - coupling_bias grid
      - noise_sensitivity grid
      - matrise med slutt-koherens (attraktor)
    """
    coupling_values = np.linspace(-0.2, 0.2, 40)
    noise_values = np.linspace(0.5, 1.5, 40)

    wells = np.zeros((len(coupling_values), len(noise_values)))

    for i, cb in enumerate(coupling_values):
        for j, ns in enumerate(noise_values):
            model = CoreToyModel(coupling_bias=cb, noise_sensitivity=ns)
            traj = model.run(steps=1500)

            # Ta middel av siste del → estimer attraktor
            final_mean = np.mean(traj[-200:])
            wells[i, j] = final_mean

    return coupling_values, noise_values, wells


if __name__ == "__main__":
    cb, ns, wells = find_coherence_wells()

    plt.figure(figsize=(8, 6))
    plt.imshow(
        wells.T,
        origin="lower",
        extent=[cb[0], cb[-1], ns[0], ns[-1]],
        aspect="auto"
    )
    plt.colorbar(label="Stabil koherens (attraktor)")
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")
    plt.title("Koherens-brønner i parameterrommet")
    plt.show()
