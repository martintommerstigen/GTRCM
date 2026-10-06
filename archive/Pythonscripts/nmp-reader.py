import numpy as np
import matplotlib.pyplot as plt

wells = np.load("coherence_wells.npy")

plt.imshow(wells, origin="lower", aspect="auto")
plt.colorbar(label="Stabil koherens")
plt.title("Koherens-brønner")
plt.xlabel("Coupling bias index")
plt.ylabel("Noise sensitivity index")
plt.show()