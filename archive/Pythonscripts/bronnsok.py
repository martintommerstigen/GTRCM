# well_explorer.py
import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def explore_wells(noise_levels, bias_levels, runs=10, steps=400):
    mean_C = np.zeros((len(noise_levels), len(bias_levels)))
    var_C = np.zeros_like(mean_C)

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            finals = []

            for r in range(runs):
                model = CoreToyModel(
                    genome_noise_sensitivity=noise,
                    genome_coupling_bias=bias,
                    genome_metabolic_efficiency=1.0,
                )

                # driv systemet med svake svingninger i input-koherens
                for t in range(steps):
                    input_coh = 0.5 + 0.2 * np.sin(2 * np.pi * t / 50.0)
                    perturb = {
                        "coherence": float(input_coh),
                        "energy": 0.2,
                        "entropy": 0.05,
                    }
                    state = model.step(perturb)

                finals.append(state["coherence"])

            mean_C[i, j] = np.mean(finals)
            var_C[i, j] = np.var(finals)

    return mean_C, var_C

noise = np.linspace(0.5, 1.5, 40)
bias = np.linspace(-0.2, 0.2, 40)

mean_C, var_C = explore_wells(noise, bias)

plt.figure(figsize=(12,5))

plt.subplot(1,2,1)
plt.imshow(mean_C, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.title("Middel-koherens (drevet system)")
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.colorbar(label="Mean C")

plt.subplot(1,2,2)
plt.imshow(var_C, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.title("Varians (dybde på brønn)")
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.colorbar(label="Var(C)")

plt.tight_layout()
plt.show()