import numpy as np
import matplotlib.pyplot as plt

from core_toy_model import CoreToyModel

def basin_scan(noise_levels, bias_levels, runs=20, steps=300):
    result = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            final_cs = []

            for _ in range(runs):
                model = CoreToyModel(
                    noise_sensitivity=noise,
                    coupling_bias=bias,
                    seed=np.random.randint(0, 1_000_000)
                )

                for _ in range(steps):
                    state = model.step({"energy": 0.0, "info": 0.0})

                final_cs.append(state["C"])

            result[i, j] = np.var(final_cs)  # lav varians = stabil brønn

    return result

noise = np.linspace(0.5, 1.5, 40)
bias = np.linspace(-0.2, 0.2, 40)

basin = basin_scan(noise, bias)

plt.imshow(basin, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Attractor-robusthet (lav varians = stabil brønn)")
plt.colorbar(label="Var(C)")
plt.show()