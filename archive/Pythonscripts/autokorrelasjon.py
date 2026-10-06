import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def autocorr(x):
    x = np.array(x)
    return np.corrcoef(x[:-1], x[1:])[0,1]

def autocorr_map(noise_levels, bias_levels, steps=2000):
    A = np.zeros((len(noise_levels), len(bias_levels)))

    for i, noise in enumerate(noise_levels):
        for j, bias in enumerate(bias_levels):
            model = CoreToyModel(
                genome_noise_sensitivity=noise,
                genome_coupling_bias=bias
            )

            Cs = []
            for _ in range(steps):
                state = model.step({"coherence":0.5,"energy":0.0,"entropy":0.0})
                Cs.append(state["coherence"])

            A[i,j] = autocorr(Cs)

    return A

noise = np.linspace(0.5,1.5,40)
bias = np.linspace(-0.2,0.2,40)

A = autocorr_map(noise,bias)

plt.imshow(A,origin="lower",aspect="auto",
           extent=[bias[0],bias[-1],noise[0],noise[-1]])
plt.xlabel("Coupling bias")
plt.ylabel("Noise sensitivity")
plt.title("Autokorrelasjon (kritisk nærhet)")
plt.colorbar(label="lag-1 autocorr")
plt.show()