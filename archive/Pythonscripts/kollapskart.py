import numpy as np
import matplotlib.pyplot as plt
from core_toy_model import CoreToyModel

def collapse_map(impulses, durations, entropies, steps=400):
    cm = np.zeros((len(impulses), len(durations)))

    for i, amp in enumerate(impulses):
        for j, dur in enumerate(durations):
            model = CoreToyModel()

            Cs = []

            for t in range(steps):
                if t < dur:
                    perturb = {
                        "coherence": 0.2,   # desynkroniserende signal
                        "energy": amp,
                        "entropy": entropies
                    }
                else:
                    perturb = {
                        "coherence": 0.5,
                        "energy": 0.0,
                        "entropy": 0.0
                    }

                state = model.step(perturb)
                Cs.append(state["coherence"])

            # kollaps hvis systemet ikke henter seg inn igjen
            if np.mean(Cs[-50:]) < 0.3:
                cm[i, j] = 1.0

    return cm

impulses = np.linspace(0.0, 2.0, 40)
durations = np.arange(1, 80)
entropies = 0.5  # konstant støynivå i miljøet

cm = collapse_map(impulses, durations, entropies)

plt.imshow(cm, origin="lower", aspect="auto",
           extent=[durations[0], durations[-1], impulses[0], impulses[-1]])
plt.xlabel("Impuls-varighet (steps)")
plt.ylabel("Impuls-styrke")
plt.title("Kollapskart med informasjons- og entropiperturbasjon")
plt.colorbar(label="1 = kollaps")
plt.show()