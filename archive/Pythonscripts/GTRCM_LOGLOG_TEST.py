# ============================================================
# GTRCM_LOGLOG_TEST.py
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# ------------------------------------------------------------
# LIM INN DINE DATA HER
# ------------------------------------------------------------

data = [
    # noise, align, g
    (0.01, 0.714, 0.172),
    (0.01, 0.857, 0.142),
    (0.01, 1.000, 0.024),

    (0.02, 0.714, 0.111),
    (0.02, 0.857, 0.096),
    (0.02, 1.000, 0.084),

    (0.04, 0.714, 0.203),
    (0.04, 1.000, 0.038),

    (0.08, 0.571, 0.158),
    (0.08, 0.714, 0.080),
    (0.08, 0.857, 0.165),
    (0.08, 1.000, 0.038),
]

data = np.array(data)

noise = data[:,0]
align = data[:,1]
g = data[:,2]

# ------------------------------------------------------------
# FILTER: small-fluctuation regime
# ------------------------------------------------------------

mask = g < 0.3

noise = noise[mask]
align = align[mask]
g = g[mask]

# ------------------------------------------------------------
# TEST VARIABLE
# ------------------------------------------------------------

x = noise / np.sqrt(align)

# ------------------------------------------------------------
# LOG-LOG FIT
# ------------------------------------------------------------

logx = np.log(x)
logg = np.log(g)

coeff = np.polyfit(logx, logg, 1)
slope = coeff[0]

print("\nSlope (expected ~1):", slope)

# ------------------------------------------------------------
# PLOT
# ------------------------------------------------------------

plt.figure()
plt.scatter(logx, logg)

# fitted line
xfit = np.linspace(min(logx), max(logx), 100)
yfit = slope * xfit + coeff[1]

plt.plot(xfit, yfit)

plt.xlabel("log(noise / sqrt(align))")
plt.ylabel("log(g'/g)")
plt.title(f"log-log slope = {slope:.2f}")
plt.grid()

plt.show()