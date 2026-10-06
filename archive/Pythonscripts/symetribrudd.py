import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def attractor_level_map(noise_levels, bias_levels, runs=10, steps=500):
    mean_map = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            finals = []

            for _ in range(runs):
                model = CoreToyModel(
                    genome_noise_sensitivity=noise,
                    genome_coupling_bias=bias
                )

                for _ in range(steps):
                    state = model.step({
                        "coherence": 0.5,
                        "energy": 0.0,
                        "entropy": 0.01
                    })

                finals.append(state["coherence"])

            mean_map[i, j] = np.mean(finals)

    return mean_map

noise = np.linspace(0.5, 1.5, 40)
bias = np.linspace(-0.2, 0.2, 40)

meanC = attractor_level_map(noise, bias)

plt.imshow(meanC, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Middel-koherens (attractor-nivå)")
plt.colorbar(label="Mean C")
plt.show()