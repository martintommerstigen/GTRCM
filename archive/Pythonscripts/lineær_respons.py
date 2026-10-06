import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def local_sensitivity(bias_center=0.16, eps=0.005, steps=500):
    def steady_c(bias):
        model = CoreToyModel(genome_coupling_bias=bias)
        for _ in range(steps):
            model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})
        return model.C

    c1 = steady_c(bias_center - eps)
    c2 = steady_c(bias_center + eps)
    return (c2 - c1) / (2 * eps)

biases = np.linspace(-0.2, 0.3, 80)
sens = [local_sensitivity(b) for b in biases]

plt.plot(biases, sens)
plt.xlabel("Coupling bias")
plt.ylabel("dC/dbias (lokal følsomhet)")
plt.title("Lokal respons – hvor mutasjoner faktisk betyr noe")
plt.show()