# gtrcm_gpu_pipeline.py

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# GPU (fallback hvis ikke tilgjengelig)
try:
    import cupy as cp
    GPU = True
except:
    GPU = False

# =========================
# CONFIG
# =========================
WINDOW = 200
GAMMA_TW = 0.224084203610

# =========================
# DATA LOADING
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

def local_exponent(t, skew):
    log_t = np.log(t)
    log_s = np.log(np.abs(skew) + 1e-12)
    return -np.gradient(log_s, log_t)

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
# COLLAPSE SCORE (GPU/CPU)
# =========================
def collapse_score_np(x, y, bins=50):
    bins_edges = np.linspace(np.min(x), np.max(x), bins)
    inds = np.digitize(x, bins_edges)

    score = 0
    count = 0

    for i in range(1, bins):
        mask = inds == i
        if np.sum(mask) > 10:
            score += np.var(y[mask])
            count += 1

    return score / (count + 1e-8)


def collapse_score_gpu(x, y, bins=50):
    inds = cp.digitize(x, cp.linspace(cp.min(x), cp.max(x), bins))
    score = 0
    count = 0

    for i in range(1, bins):
        mask = inds == i
        if cp.sum(mask) > 10:
            score += cp.var(y[mask])
            count += 1

    return score / (count + 1e-8)

# =========================
# GPU SWEEP
# =========================
def gpu_sweep(g, t, y):
    if not GPU:
        print("GPU ikke tilgjengelig → fallback til CPU sweep")
        return cpu_sweep(g, t, y)

    g = cp.array(g)
    t = cp.array(t)
    y = cp.array(y)

    alphas = cp.linspace(0.1, 1.0, 80)
    gstars = cp.linspace(cp.min(g), cp.max(g), 150)

    best_score = 1e20
    best_alpha = None
    best_gstar = None

    for alpha in alphas:
        t_scaled = t ** alpha

        for gstar in gstars:
            x = (g - gstar) * t_scaled
            score = collapse_score_gpu(x, y)

            if score < best_score:
                best_score = score
                best_alpha = float(alpha.get())
                best_gstar = float(gstar.get())

    return best_alpha, best_gstar, float(best_score)

# =========================
# CPU SWEEP (fallback)
# =========================
def cpu_sweep(g, t, y):
    alphas = np.linspace(0.1, 1.0, 80)
    gstars = np.linspace(np.min(g), np.max(g), 150)

    best_score = 1e20
    best_alpha = None
    best_gstar = None

    for alpha in alphas:
        t_scaled = t ** alpha

        for gstar in gstars:
            x = (g - gstar) * t_scaled
            score = collapse_score_np(x, y)

            if score < best_score:
                best_score = score
                best_alpha = alpha
                best_gstar = gstar

    return best_alpha, best_gstar, best_score

# =========================
# MAIN PIPELINE
# =========================
def run_pipeline(path):

    data = load_data(path)

    # build field
    h = build_h(data)

    # IMPORTANT: use increments (correct observable)
    dh = np.diff(h)

    skew = rolling_skew(dh, WINDOW)
    t = np.arange(1, len(skew)+1)

    beta = local_exponent(t, skew)

    g_series = estimate_g_series(data)
    g_series = g_series[:len(t)]

    y = skew - GAMMA_TW

    print("Starter GPU/CPU sweep...")

    alpha, g_star, score = gpu_sweep(g_series, t, y)

    print("\n===== RESULT =====")
    print("BEST ALPHA:", alpha)
    print("BEST g*:", g_star)
    print("SCORE:", score)

    x = (g_series - g_star) * t**alpha

    # =========================
    # PLOTS
    # =========================
    plt.figure(figsize=(12,8))

    plt.subplot(2,2,1)
    plt.loglog(t, np.abs(skew) + 1e-12)
    plt.title("Skew vs t")

    plt.subplot(2,2,2)
    plt.plot(t, beta)
    plt.axhline(1/3, linestyle='--')
    plt.title("Local exponent")

    plt.subplot(2,2,3)
    plt.scatter(x, y, s=3)
    plt.title(f"Collapse (alpha={alpha:.3f})")

    plt.subplot(2,2,4)
    plt.plot(t, g_series)
    plt.title("g(t)")

    plt.tight_layout()
    plt.savefig("output_gpu.png")
    print("Lagret: output_gpu.png")

# =========================
# RUN
# =========================
if __name__ == "__main__":
    run_pipeline("data_bio.csv")
