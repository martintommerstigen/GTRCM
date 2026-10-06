import numpy as np
import matplotlib.pyplot as plt

from core_toy_model import CoreToyModel

def response_time(intensities, steps=200, settle_threshold=0.01):
    taus = []

    for amp in intensities:
        model = CoreToyModel()

        # Gi en kort impuls
        for t in range(steps):
            if t < 10:
                perturb = {"coherence": 0.5, "energy": amp, "entropy": 0.0}
            else:
                perturb = {"coherence": 0.5, "energy": 0.0, "entropy": 0.0}

            state = model.step(perturb)

        # Mål hvor lang tid det tar å returnere til baseline (0.5)
        model = CoreToyModel()
        baseline = 0.5
        tau = steps

        for t in range(steps):
            if t < 10:
                perturb = {"coherence": 0.5, "energy": amp, "entropy": 0.0}
            else:
                perturb = {"coherence": 0.5, "energy": 0.0, "entropy": 0.0}

            state = model.step(perturb)
            if abs(state["coherence"] - baseline) < settle_threshold:
                tau = t
                break

        taus.append(tau)

    return np.array(taus)


# --- PARAMETERROM ---
intensities = np.linspace(0.0, 1.0, 20)

taus = response_time(intensities)

plt.plot(intensities, taus)
plt.xlabel("Impuls-intensitet")
plt.ylabel("Respons-tid (tau)")
plt.title("Treghet / Critical Slowing Down")
plt.show()