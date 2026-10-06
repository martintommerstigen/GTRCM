import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import matplotlib.cm as cm

# --- GTRCM TENSOR LAB v1.0: THE FIELD ITSELF ---
# Basert på "GTRCM - Med tensormatematikk.pdf"
# Vi simulerer T_mu_nu dynamikk via Landau-de Gennes teorien.

# KONFIGURASJON AV UNIVERSET
N = 100              # Grid størrelse (NxN)
DT = 0.01            # Tidssteg
STEPS_PER_FRAME = 20 # Hvor fort animasjonen går
ELASTICITY = 0.5     # (L) Hvor mye feltet motsetter seg å bøyes (Stivhet)
GAMMA = 1.0          # Mobilitet (Hvor fort feltet reagerer)

# Parameter for "Bulk Energy" (Potensialbrønnen)
# A < 0: Vi vil ha orden (Nematisk fase). A > 0: Vi vil ha kaos (Isotropisk).
# Vi starter med A = 1.0 (Kaos) og kjøler ned systemet.
INITIAL_A = 1.0      
TARGET_A = -1.5      # Målet for faseovergangen
COOLING_RATE = 0.005 # Hvor fort vi "kjøler ned" universet (Skaper orden)

class TensorField:
    def __init__(self, size):
        self.size = size
        # Q-tensoren har 2 komponenter i 2D: q1 og q2.
        # Q = [[q1, q2], [q2, -q1]]
        # Vi starter med små tilfeldige fluktuasjoner (Beta-felt støy)
        self.q1 = np.random.normal(0, 0.01, (size, size))
        self.q2 = np.random.normal(0, 0.01, (size, size))
        self.A = INITIAL_A 

    def laplacian(self, field):
        """Beregner naboskapspåvirkning (Elastisk kraft)"""
        # Dette tilsvarer diffusjonsleddet L * nabla^2 T
        return (np.roll(field, 1, axis=0) + np.roll(field, -1, axis=0) +
                np.roll(field, 1, axis=1) + np.roll(field, -1, axis=1) - 
                4 * field)

    def evolve(self):
        """Løser feltligningen for ett tidssteg"""
        
        # 1. Metamorfose (Endre miljøet): Senk A gradvis
        if self.A > TARGET_A:
            self.A -= COOLING_RATE

        # 2. Beregn Invariantene
        # Koherens (S^2) er proporsjonal med sporet av Q^2
        # C = 2 * (q1^2 + q2^2)
        Q_squared = self.q1**2 + self.q2**2
        
        # 3. Den Frie Energien (Derivert mhp Q)
        # f_bulk = (A/2)*Tr(Q^2) + (C/4)*(Tr(Q^2))^2
        # df/dQ = A*Q + C*Tr(Q^2)*Q
        # (Vi bruker C=1 for metning)
        
        # Molekylærfeltet (Hva feltet "vil" lokalt)
        # Dette leddet sier: "Bli ryddig!" eller "Bli kaotisk!" avhengig av A.
        H_bulk_1 = -self.A * self.q1 - 2.0 * Q_squared * self.q1
        H_bulk_2 = -self.A * self.q2 - 2.0 * Q_squared * self.q2
        
        # Elastisk felt (Hva naboene gjør)
        # Dette leddet sier: "Lign på naboene dine!" (Glatthet)
        H_elastic_1 = ELASTICITY * self.laplacian(self.q1)
        H_elastic_2 = ELASTICITY * self.laplacian(self.q2)
        
        # 4. Oppdater feltet (Gradientflyt)
        # dQ/dt = Gamma * (H_bulk + H_elastic)
        self.q1 += GAMMA * (H_bulk_1 + H_elastic_1) * DT
        self.q2 += GAMMA * (H_bulk_2 + H_elastic_2) * DT

    def get_coherence(self):
        """Returnerer skalarfeltet for Koherens (S)"""
        return np.sqrt(self.q1**2 + self.q2**2)

    def get_director(self):
        """Returnerer orienteringsvinkelen (Linje-feltet)"""
        # Vinkel theta = 0.5 * arctan(q2 / q1)
        return 0.5 * np.arctan2(self.q2, self.q1)

# --- VISUALISERING ---
def run_simulation():
    field = TensorField(N)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 6))
    plt.suptitle("GTRCM Tensor Lab v1.0: Emergens av Topologiske Defekter", fontsize=16)

    # Plot 1: Koherens (Tetthet av orden)
    im1 = ax1.imshow(field.get_coherence(), cmap='inferno', vmin=0, vmax=1, origin='lower')
    ax1.set_title("Koherens-Tetthet (Skalar S)")
    ax1.axis('off')

    # Plot 2: Relasjonsfeltet (Direktør-feltet)
    # Vi bruker quiver (piler) men husk: i GTRCM er dette LINJER (n ~ -n)
    # Farger representerer vinkel for å se domenestrukturer
    X, Y = np.meshgrid(np.arange(0, N, 2), np.arange(0, N, 2)) # Downsample for visualisering
    
    def update(frame):
        for _ in range(STEPS_PER_FRAME):
            field.evolve()
        
        # Oppdater Koherens-bildet
        S = field.get_coherence()
        im1.set_data(S)
        
        # Oppdater Tekst
        status = "URSUPPE (Kaos)" if field.A > 0 else "STRUKTURERING (Faseovergang)"
        if field.A <= TARGET_A: status = "STABILISERT (Topologisk Låst)"
        ax1.set_xlabel(f"Temp (A): {field.A:.3f} | Status: {status}")

        # Oppdater Direktør-feltet
        ax2.clear()
        theta = field.get_director()
        # Vektorkomponenter for visualisering (n_x, n_y)
        U = np.cos(theta)
        V = np.sin(theta)
        
        # Vis bare hver 4. pil for ryddighet
        step = 4
        ax2.quiver(np.arange(0, N, step), np.arange(0, N, step), 
                   U[::step, ::step], V[::step, ::step], 
                   S[::step, ::step], # Fargelegg etter styrke
                   cmap='viridis', pivot='mid', headlength=0, headaxislength=0) # Headlength=0 gjør dem til linjer!
        
        ax2.set_title("Relasjonsfeltet T_mu_nu (Line-Field)")
        ax2.axis('off')
        
        # Finn og marker defekter (Steder med lav koherens)
        # Dette er GTRCMs "Partikler"
        defects = np.argwhere(S < 0.2)
        if len(defects) > 0 and field.A < 0:
            ax1.scatter(defects[:,1], defects[:,0], c='cyan', s=1, alpha=0.5)

    ani = FuncAnimation(fig, update, interval=1, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run_simulation()