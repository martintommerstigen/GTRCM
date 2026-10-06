import numpy as np
import matplotlib.pyplot as plt

from core_toy_model import CoreToyModel

def attractor_map(noise_levels, bias_levels, runs=10, steps=400):
    mean_C = np.zeros((len(noise_levels), len(bias_levels)))
    var_C = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            finals = []

            for _ in range(runs):
                model = CoreToyModel(
                    genome_noise_sensitivity=noise,
                    genome_coupling_bias=bias,
                )

                for _ in range(steps):
                    state = model.step({
                        "coherence": 0.5,
                        "energy": 0.0,
                        "entropy": 0.0
                    })

                finals.append(state["coherence"])

            mean_C[i, j] = np.mean(finals)
            var_C[i, j] = np.var(finals)

    return mean_C, var_C


noise = np.linspace(0.5, 1.5, 40)
bias = np.linspace(-0.2, 0.2, 40)

mean_C, var_C = attractor_map(noise, bias)

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.imshow(mean_C, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Middel-koherens (attractor-nivå)")
plt.colorbar(label="Mean C")

plt.subplot(1,2,2)
plt.imshow(var_C, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Robusthet (lav varians = dyp brønn)")
plt.colorbar(label="Var(C)")

plt.tight_layout()
plt.show()