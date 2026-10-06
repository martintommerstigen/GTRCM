import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def critical_proximity(noise_levels, bias_levels, steps=2000):
    score = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            model = CoreToyModel(
                genome_noise_sensitivity=noise,
                genome_coupling_bias=bias
            )

            Cs = []
            for _ in range(steps):
                state = model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.01})
                Cs.append(state["coherence"])

            Cs = np.array(Cs)
            var = np.var(Cs)
            autocorr = np.corrcoef(Cs[:-1], Cs[1:])[0, 1]

            score[i, j] = var * autocorr  # høy = nær kritisk regime

    return score

noise = np.linspace(0.5, 1.5, 40)
bias = np.linspace(-0.2, 0.2, 40)

crit = critical_proximity(noise, bias)

plt.imshow(crit, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Kritisk nærhet (var * autocorr)")
plt.colorbar(label="Criticality score")
plt.show()