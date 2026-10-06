import numpy as np
import pandas as pd
from numba import njit
import matplotlib.pyplot as plt

# =========================
# CONFIG
# =========================
WINDOW = 200
GAMMA_TW = 0.224084203610
G_SEARCH = np.linspace(-1e6, 1e6, 200)
CLASS_THRESH_STRICT = 0.05
CLASS_THRESH_LOOSE = 0.15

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
# CORE TRANSFORM
# =========================
def build_h(data):
    return np.cumsum(data)

@njit
def compute_hmax(series):
    hmax = np.empty_like(series)
    current_max = series[0]
    for i in range(len(series)):
        if series[i] > current_max:
            current_max = series[i]
        hmax[i] = current_max
    return hmax

# =========================
# STATS
# =========================
def rolling_skew(data, window):
    n = len(data)
    skew = np.zeros(n - window)

    for i in range(n - window):
        segment = data[i:i+window]
        mean = np.mean(segment)
        std = np.std(segment)

        if std == 0:
            skew[i] = 0
        else:
            skew[i] = np.mean(((segment - mean)/std)**3)

    return skew

def local_exponent(t, skew):
    log_t = np.log(t)
    log_s = np.log(np.abs(skew) + 1e-12)
    beta = -np.gradient(log_s, log_t)
    return beta

# =========================
# DYNAMIC g(t)
# =========================
def estimate_g_series(data, window=WINDOW):
    g_series = np.zeros(len(data) - window)

    for i in range(len(g_series)):
        segment = data[i:i+window]

        var = np.var(segment)
        grad = np.mean(np.abs(np.diff(segment)))
        noise = np.std(segment - np.mean(segment))

        if var == 0:
            g_series[i] = 0
        else:
            g_series[i] = (grad**2 * noise) / (var**3 + 1e-12)

    return g_series

# =========================
# FIND g*
# =========================
def find_g_star(g_series, t, skew, gamma_tw):
    best_g = None
    best_score = 1e18

    for g_star in np.linspace(np.min(g_series), np.max(g_series), 200):
        x = (g_series - g_star) * t**(1/3)
        y = skew - gamma_tw

        # bin x for collapse quality
        bins = np.linspace(np.min(x), np.max(x), 50)
        digitized = np.digitize(x, bins)

        variance = 0
        count = 0

        for i in range(1, len(bins)):
            mask = digitized == i
            if np.sum(mask) > 5:
                variance += np.var(y[mask])
                count += 1

        if count > 0:
            score = variance / count
        else:
            score = 1e18

        if score < best_score:
            best_score = score
            best_g = g_star

    return best_g

# =========================
# CLASSIFICATION
# =========================
def classify(beta_series):
    mean_beta = np.mean(beta_series[-50:])

    if abs(mean_beta - 1/3) < CLASS_THRESH_STRICT:
        return "KPZ"
    elif abs(mean_beta - 1/3) < CLASS_THRESH_LOOSE:
        return "TRANSITION"
    else:
        return "NON-KPZ"

# =========================
# MAIN PIPELINE
# =========================
def run_pipeline(path):
    data = load_data(path)

    # Build h
    h = build_h(data)
    dh = np.diff(h)

    skew = rolling_skew(dh, WINDOW)
    t = np.arange(1, len(skew)+1)

    beta = local_exponent(t, skew)

    # Dynamic g(t)
    g_series = estimate_g_series(data)
    g_series = g_series[:len(t)]

    # Estimate g*
    g_star = find_g_star(g_series, t, skew, GAMMA_TW)

    # Rescale
    x = (g_series - g_star) * t**(1/3)
    y = skew - GAMMA_TW

    # Classification
    regime = classify(beta)

    print("g*:", g_star)
    print("Regime:", regime)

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
    plt.title("Collapse")

    plt.subplot(2,2,4)
    plt.plot(t, g_series)
    plt.title("g(t)")

    plt.tight_layout()
    plt.savefig("output.png")

# =========================
# RUN
# =========================
if __name__ == "__main__":
    run_pipeline("data_bio.csv")
