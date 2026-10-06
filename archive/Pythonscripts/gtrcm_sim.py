import numpy as np
import matplotlib.pyplot as plt
from scipy.fft import fft2, fftshift

# ==========================================
# GTRCM LAB: TRIPPELPUNKT-SIMULATOR
# ==========================================

# 1. KONFIGURASJON (Gylne Snitt Innstillinger)
# ------------------------------------------
N = 256              # Oppløsning (høyere = mer detaljer)
steps = 5000         # Tid (må kjøres lenge for å finne balansen)
dt = 0.01            # Tidssteg

# Fysikk-parametere
D = 0.15             # Diffusjon: Lav nok til å tillate skarpe kanter (ikke tåke)
Noise_Level = 0.20   # Beta-trykk: Høyt nok til å skape liv (ikke stillstand)
Lambda = 0.05        # Metabolsk kostnad: Prisen for struktur (skaper øyer)
Inertia = 0.90       # Treghet/Minne: Hvor mye den husker (0.0=Glemsk, 1.0=Frosset)

# 2. INITIALISERING
# ------------------------------------------
# Vi starter med Beta-kaos (galaktisk støy)
C = np.random.randn(N, N) * 0.1
C_prev = C.copy() # Minnet starter likt som nåtiden

# Hjelpefunksjon for romlig relasjonering (Nabo-sjekk)
def laplacian(Z):
    return (
        np.roll(Z, 1, 0) + np.roll(Z, -1, 0) +
        np.roll(Z, 1, 1) + np.roll(Z, -1, 1) -
        4 * Z
    )

print(f"Starter GTRCM simulering... ({steps} tidssteg)")

# 3. HOVEDSLØYFE (Ligning A + Tid)
# ------------------------------------------
for i in range(steps):
    
    # A. Beregn kreftene
    # ------------------
    diff = D * laplacian(C)             # Spredning (Alpha-glatting)
    reaction = C - C**3                 # Identitet (Vil være +1 eller -1)
    decay = -Lambda * C                 # Entropi (Alt koster energi)
    beta_flux = Noise_Level * np.random.randn(N, N) # Kvantestøy fra "utsiden"
    
    # B. Oppdater feltet (Foreløpig endring)
    change = dt * (diff + reaction + decay + beta_flux)
    C_new = C + change
    
    # C. Påfør Treghet (Tiden virker)
    # Dette gir feltet "Masse". Det motsetter seg momentan endring.
    C = Inertia * C_new + (1 - Inertia) * C_prev
    
    # D. Lagre historikk
    C_prev = C_new

    # (Valgfritt) Print status underveis
    if i % 1000 == 0:
        print(f"Simulerer steg {i}...")

# 4. ANALYSE (Fourier & Resonans)
# ------------------------------------------
F = fftshift(fft2(C))
power = np.abs(F)**2

# Beregn radialt spektrum (Sjekk for Power Law)
y, x = np.indices((N, N))
center = np.array([(N-1)/2, (N-1)/2])
r = np.sqrt((x - center[1])**2 + (y - center[0])**2).astype(int)
tbin = np.bincount(r.ravel(), power.ravel())
nr = np.bincount(r.ravel())
radial_profile = tbin / np.maximum(nr, 1) # Unngå dele på null

# 5. VISUALISERING
# ------------------------------------------
plt.figure(figsize=(16, 6))

# Panel 1: Virkeligheten (Alpha-struktur)
plt.subplot(1, 3, 1)
plt.imshow(C, cmap="twilight", interpolation='bicubic') # Twilight er fin for fase-blanding
plt.title(f"GTRCM Trippelpunkt\n(D={D}, Støy={Noise_Level}, Mem={Inertia})")
plt.axis('off')

# Panel 2: Frekvensrommet (Beta-geometri)
plt.subplot(1, 3, 2)
plt.imshow(np.log10(power + 1), cmap="inferno")
plt.title("Resonans-Geometri (Fourier)")
plt.axis('off')

# Panel 3: Matematisk Bevis (Kritikalitet)
plt.subplot(1, 3, 3)
plt.loglog(radial_profile[1:N//2], label="Simulering")
# Legg til en perfekt 1/f støy linje for sammenligning
ref_x = np.arange(1, N//2)
ref_y = 10**6 * ref_x**(-1.5) # Teoretisk ideell helning (-1.5 til -2.0)
plt.loglog(ref_x, ref_y, 'r--', alpha=0.5, label="Teoretisk Kritikalitet")

plt.title("Resonans-Sjekk")
plt.xlabel("Frekvens (k)")
plt.ylabel("Energi (P)")
plt.legend()
plt.grid(True, which="both", alpha=0.3)

plt.tight_layout()
plt.show()