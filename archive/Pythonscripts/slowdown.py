import numpy as np
from core_toy_model import CoreToyModel

def critical_slowing_map(bias_values, noise_values):
    tau = np.zeros((len(noise_values), len(bias_values)))

    for i, noise in enumerate(noise_values):
        for j, bias in enumerate(bias_values):
            model = CoreToyModel(
                genome_coupling_bias=bias,
                genome_noise_sensitivity=noise
            )

            Cs = []
            for _ in range(600):
                state = model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})
                Cs.append(state["coherence"])

            Cs = np.array(Cs)
            autocorr = np.corrcoef(Cs[:-1], Cs[1:])[0,1]
            tau[i, j] = 1.0 / (1.0 - autocorr + 1e-6)

    return tau

bias = np.linspace(-0.2, 0.2, 40)
noise = np.linspace(0.5, 1.5, 40)

tau = critical_slowing_map(bias, noise)

import matplotlib.pyplot as plt
plt.imshow(tau, origin="lower", aspect="auto",
           extent=[bias[0], bias[-1], noise[0], noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Kritisk slowing down (tidsskala tau)")
plt.colorbar(label="Tau")
plt.show()