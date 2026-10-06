import numpy as np
import matplotlib.pyplot as plt

class CoreToyModel:
    def __init__(self, coupling_bias=0.0, noise_sensitivity=1.0, dt=0.05):
        self.coupling_bias = coupling_bias
        self.noise_sensitivity = noise_sensitivity
        self.dt = dt

    def step(self, C, E):
        # Enkel ikke-lineær dynamikk inspirert av systemet ditt
        resonance = np.tanh(2.0 * (C + self.coupling_bias))
        intake = resonance * (0.5 + 0.5 * abs(C))
        expense = (0.2 + 0.8 * abs(C)) * (0.5 + 0.5 * E)

        dE = intake - expense
        dC = 0.8 * resonance - 0.6 * C + 0.1 * E

        # Litt "termisk" støy
        noise = self.noise_sensitivity * 0.02 * np.random.randn()

        E_next = E + self.dt * dE
        C_next = C + self.dt * dC + noise * self.dt

        return C_next, E_next

def simulate(model, C0, E0, steps=400):
    C, E = C0, E0
    for _ in range(steps):
        C, E = model.step(C, E)
    return C, E

def multistability_map():
    biases = np.linspace(-0.2, 0.2, 40)
    noises = np.linspace(0.5, 1.5, 40)

    attractor_spread = np.zeros((len(noises), len(biases)))

    for i, ns in enumerate(noises):
        for j, cb in enumerate(biases):
            model = CoreToyModel(coupling_bias=cb, noise_sensitivity=ns)

            final_states = []
            for _ in range(20):  # forskjellige initialtilstander
                C0 = np.random.uniform(0.0, 1.0)
                E0 = np.random.uniform(0.0, 1.0)
                Cf, Ef = simulate(model, C0, E0)
                final_states.append(Cf)

            attractor_spread[i, j] = np.std(final_states)

    return biases, noises, attractor_spread

if __name__ == "__main__":
    cb, ns, spread = multistability_map()

    plt.figure(figsize=(8, 6))
    plt.imshow(spread, origin="lower",
               extent=[cb.min(), cb.max(), ns.min(), ns.max()],
               aspect="auto")
    plt.colorbar(label="Attractor spread (multistability)")
    plt.xlabel("Coupling Bias")
    plt.ylabel("Noise Sensitivity")
    plt.title("Multistability-kart: hvor mange koherens-brønner finnes?")
    plt.show()