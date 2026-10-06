import numpy as np
import matplotlib.pyplot as plt

from core_toy_model import CoreToyModel

def impulse_tolerance(impulses, durations, steps=500):
    collapse = np.zeros((len(impulses), len(durations)))

    for i, amp in enumerate(impulses):
        for j, dur in enumerate(durations):
            model = CoreToyModel()

            Cs = []

            for t in range(steps):
                if t < dur:
                    perturb = {
                        "coherence": 0.5,
                        "energy": amp,
                        "entropy": 0.0
                    }
                else:
                    perturb = {
                        "coherence": 0.5,
                        "energy": 0.0,
                        "entropy": 0.0
                    }

                state = model.step(perturb)
                Cs.append(state["coherence"])

            # hvis den ikke vender tilbake til attractoren
            collapse[i, j] = 1.0 if np.mean(Cs[-50:]) < 0.4 else 0.0

    return collapse


impulses = np.linspace(0.0, 2.0, 40)
durations = np.arange(1, 60)

cm = impulse_tolerance(impulses, durations)

plt.imshow(cm, origin="lower", aspect="auto",
           extent=[durations[0], durations[-1], impulses[0], impulses[-1]])
plt.xlabel("Impuls-varighet (steps)")
plt.ylabel("Impuls-styrke")
plt.title("Kollapskart: hvor systemet tåler støt")
plt.colorbar(label="1 = kollaps")
plt.show()