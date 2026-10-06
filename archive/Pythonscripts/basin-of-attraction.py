import numpy as np
import matplotlib.pyplot as plt

from core_toy_model import CoreToyModel

def local_basin(target_bias, target_noise, trials=50, steps=300):
    finals = []

    for _ in range(trials):
        model = CoreToyModel(
            noise_sensitivity=target_noise,
            coupling_bias=target_bias,
            seed=np.random.randint(0, 1_000_000)
        )

        for _ in range(steps):
            state = model.step({"energy": 0.0, "info": 0.0})

        finals.append(state["C"])

    return np.array(finals)

bias = 0.0
noise = 1.0

final_cs = local_basin(bias, noise)

plt.hist(final_cs, bins=20)
plt.xlabel("Slutt-koherens C")
plt.ylabel("Antall runs")
plt.title("Lokalt basin-of-attraction rundt valgt parameterpunkt")
plt.show()