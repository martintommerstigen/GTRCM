import numpy as np
import pandas as pd

np.random.seed(42)

N = 20000
h = np.zeros(N)

nu = 0.1       # diffusjon
lam = 0.2      # ikke-linearitet
noise_amp = 0.5

for t in range(2, N):
    grad = h[t-1] - h[t-2]

    # diffusjon (stabiliserer)
    laplacian = h[t-1] - 2*h[t-2] + h[t-3] if t > 2 else 0

    nonlinear = lam * grad**2

    noise = noise_amp * np.random.normal()

    h[t] = h[t-1] + nu * laplacian + nonlinear + noise

# increments
returns = np.diff(h)

df = pd.DataFrame({"value": returns})
df.to_csv("data_bio.csv", index=False)

print("data_bio.csv laget (stabil versjon)")
