import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def shock_response(amp_list, steps=400):
    recovery = []
    for amp in amp_list:
        model = CoreToyModel()
        Cs = []
        for t in range(steps):
            if t < 20:
                perturb = {"coherence": 0.5, "energy": amp, "entropy": 0.2}
            else:
                perturb = {"coherence": 0.5, "energy": 0.0, "entropy": 0.0}
            state = model.step(perturb)
            Cs.append(state["coherence"])
        recovery.append(np.mean(Cs[-50:]))
    return recovery

amps = np.linspace(0, 2.0, 40)
rec = shock_response(amps)

plt.plot(amps, rec)
plt.xlabel("Impulsstyrke")
plt.ylabel("Slutt-koherens etter sjokk")
plt.title("Metabolsk sjokktoleranse")
plt.show()