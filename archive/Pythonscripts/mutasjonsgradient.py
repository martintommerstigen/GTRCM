import numpy as np
from core_toy_model import CoreToyModel

def mutation_gradient(center=0.168, span=0.01, points=60):
    biases = np.linspace(center - span, center + span, points)
    means = []

    for b in biases:
        model = CoreToyModel(genome_coupling_bias=b)
        for _ in range(400):
            model.step({"coherence": 0.5, "energy": 0.0, "entropy": 0.0})
        means.append(model.C)

    means = np.array(means)
    grad = np.gradient(means, biases)
    return biases, means, grad

biases, means, grad = mutation_gradient()

import matplotlib.pyplot as plt
plt.subplot(2,1,1)
plt.plot(biases, means)
plt.ylabel("Mean C")

plt.subplot(2,1,2)
plt.plot(biases, grad)
plt.ylabel("dC/dbias")
plt.xlabel("Coupling bias")

plt.suptitle("Mutasjonsgradient rundt kritisk område")
plt.show()