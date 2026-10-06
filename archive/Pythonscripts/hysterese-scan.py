# basin_advanced.py
import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def basin_scan(noise_levels, bias_levels, runs=15, steps=400):
    mean_c = np.zeros((len(noise_levels), len(bias_levels)))
    var_c = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            finals = []

            for _ in range(runs):
                model = CoreToyModel(
                    genome_noise_sensitivity=noise,
                    genome_coupling_bias=bias,
                    coherence=np.random.uniform(0.2, 0.8),
                    energy=np.random.uniform(0.3, 0.8),
                )

                for _ in range(steps):
                    perturb = {
                        "coherence": 0.5,
                        "energy": 0.0,
                        "entropy": 0.02
                    }
                    state = model.step(perturb)

                finals.append(state["coherence"])

            mean_c[i, j] = np.mean(finals)
            var_c[i, j] = np.var(finals)

    return mean_c, var_c


noise = np.linspace(0.5, 1.5, 40)
bias = np.linspace(-0.2, 0.2, 40)

mean_map, var_map = basin_scan(noise, bias)

plt.figure(figsize=(10,4))

plt.subplot(1,2,1)
plt.imshow(mean_map, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.title("Middel-koherens (attractor-nivå)")
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.colorbar(label="Mean C")

plt.subplot(1,2,2)
plt.imshow(var_map, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.title("Robusthet (lav varians = dyp brønn)")
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.colorbar(label="Var(C)")

plt.tight_layout()
plt.show()