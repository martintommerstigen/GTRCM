# threshold_scan.py
import numpy as np
import matplotlib.pyplot as plt

from core_model import CoreToyModel  # din Python-port

def measure_response(intensity, steps=500):
    model = CoreToyModel(
        genome_noise_sensitivity=1.0,
        genome_coupling_bias=0.17
    )

    base = model.coherence

    for _ in range(steps):
        model.step(
            energy=intensity,
            coherence=0.6,
            entropy=0.4
        )

    return abs(model.coherence - base)

intensities = np.linspace(0.0, 2.0, 40)
responses = [measure_response(i) for i in intensities]

plt.plot(intensities, responses)
plt.xlabel("Impuls-intensitet")
plt.ylabel("ΔC (respons)")
plt.title("Respons-terskel for 525")
plt.show()