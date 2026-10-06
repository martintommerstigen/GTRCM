# saturation_scan.py
import numpy as np
import matplotlib.pyplot as plt
from core_model import CoreToyModel

def steady_coherence(intensity):
    model = CoreToyModel(
        genome_noise_sensitivity=0.8,
        genome_coupling_bias=0.17
    )

    for _ in range(2000):
        model.step(
            energy=intensity,
            coherence=0.6,
            entropy=0.3
        )

    return model.coherence

intensities = np.linspace(0.0, 3.0, 50)
C_values = [steady_coherence(i) for i in intensities]

plt.plot(intensities, C_values)
plt.xlabel("Impuls-intensitet")
plt.ylabel("Likevekts-koherens")
plt.title("Metning av respons")
plt.show()