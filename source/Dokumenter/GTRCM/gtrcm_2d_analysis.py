# gtrcm_2d_analysis.py

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

WINDOW = 200
GAMMA_TW = 0.224084203610

# =========================
# LOAD
# =========================
def load_data(path):
    df = pd.read_csv(path)
    if 'value' in df.columns:
        data = df['value'].values
    else:
        data = df.iloc[:, 0].values
    return data.astype(np.float64)

# =========================
# BUILD FIELD
# =========================
def build_h(data):
    return np.cumsum(data)

# =========================
# STATS
# =========================
def rolling_skew(data, window):
    n = len(data)
    skew = np.zeros(n - window)

    for i in range(n - window):
        seg = data[i:i+window]
        m = np.mean(seg)
        s = np.std(seg)

        if s == 0:
            skew[i] = 0
        else:
            skew[i] = np.mean(((seg - m)/s)**3)

    return skew

# =========================
# g(t)
# =========================
def estimate_g_series(data, window=WINDOW):
    g = np.zeros(len(data) - window)

    for i in range(len(g)):
        seg = data[i:i+window]

        var = np.var(seg)
        grad = np.mean(np.abs(np.diff(seg)))
        noise = np.std(seg - np.mean(seg))

        if var == 0:
            g[i] = 0
        else:
            g[i] = (grad**2 * noise) / (var**3 + 1e-12)

    return g

# =========================
# MAIN
# =========================
def run(path):

    data = load_data(path)
    h = build_h(data)

    # korrekt observabel
    dh = np.diff(h)

    skew = rolling_skew(dh, WINDOW)
    t = np.arange(1, len(skew)+1)

    g = estimate_g_series(data)
    g = g[:len(t)]

    y = skew - GAMMA_TW

    # =========================
    # 2D VISUALISERING
    # =========================
    plt.figure(figsize=(12,10))

    # (1) g vs t
    plt.subplot(2,2,1)
    plt.scatter(t, g, s=2)
    plt.title("g(t) vs t")

    # (2) y vs g
    plt.subplot(2,2,2)
    plt.scatter(g, y, s=2)
    plt.title("y vs g")

    # (3) 2D density: (g, t) → y
    plt.subplot(2,2,3)
    plt.scatter(g, t, c=y, s=2)
    plt.colorbar(label="y")
    plt.title("2D structure: y(g,t)")

    # (4) g-dot vs g
    gdot = np.gradient(g)

    plt.subplot(2,2,4)
    plt.scatter(g[:-1], gdot[:-1], s=2)
    plt.title("Phase space: (g, g_dot)")

    plt.tight_layout()
    plt.savefig("output_2d.png")

    print("Lagret: output_2d.png")

# =========================
# RUN
# =========================
if __name__ == "__main__":
    run("data_bio.csv")
