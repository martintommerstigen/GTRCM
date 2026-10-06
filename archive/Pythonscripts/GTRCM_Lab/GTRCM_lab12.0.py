import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v12.0 THE METAMORPHIC ENGINE ---
# Endringslogg v12.0:
# - AGING AS RIGIDITY: Evnen til mutasjon (tilpasning) avtar eksponentielt med alder.
#   Gamle agenter blir "Alpha-tunge" og tåler ikke endring i miljøet.
# - DYNAMIC MEMBRANES: Soner har nå "Immunforsvar". Du slipper ikke inn hvis 
#   din koherens avviker for mye fra sonens gjennomsnitt (Markov Blanket rejection).
# - SEASONAL NOISE SHIFT: Miljøet endrer "toneart" (bias) periodisk for å straffe rigiditet.

CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 300, 
    'ABIOGENESIS_LIMIT': 450, 
    'MIGRATION_RATE': 0.05,   
    'BASE_MUTATION_RATE': 0.1, # Høyere start, men synker med alder
    'STEPS_PER_FRAME': 20,    
    'INITIAL_ENERGY': 8.0,
    'RIGIDITY_FACTOR': 0.005,  # Hvor fort "stivner" agenten? (Alpha-akkumulering)
    'SEASON_LENGTH': 200       # Hvor ofte endrer universet "reglene"?
}

# Soner definert med økende krav til orden
ZONES_SETUP = [
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.9, 'color': 'magenta', 'barrier': 0.0},
    {'name': '2. Hav',     'bias': 0.60, 'noise': 0.6, 'color': 'blue',    'barrier': 0.4},
    {'name': '3. Land',    'bias': 0.30, 'noise': 0.3, 'color': 'green',   'barrier': 0.7},
    {'name': '4. Luft',    'bias': 0.00, 'noise': 0.1, 'color': 'grey',    'barrier': 0.85},
    {'name': '5. Mental',  'bias': -0.2, 'noise': 0.05,'color': 'gold',    'barrier': 0.95}
]

TROPHIC_LINKS = { 4: 1, 3: 2, 2: 1, 1:0 } # Hvem spiser energioverskuddet til hvem?

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

class PhenotypeNode:
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age', 'last_coh', 'flexibility']

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0
        self.last_coh = 0.0
        self.flexibility = 1.0 # Starter som ren Beta-flyt (høy plastisitet)

    def update_flexibility(self):
        # GTRCM: Alpha-struktur akkumuleres over tid. Fleksibilitet (evne til endring) avtar.
        # Dette er "The Waluigi Trap" - du blir flink, men låst.
        self.flexibility = np.exp(-self.age * CONFIG['RIGIDITY_FACTOR'])

    def mutate_structural(self):
        # Mutasjon er nå avhengig av fleksibilitet. 
        # En gammel node (lav fleksibilitet) KAN IKKE endre seg mye.
        effective_mutation = CONFIG['BASE_MUTATION_RATE'] * self.flexibility
        
        if random.random() < effective_mutation:
            noise = np.random.normal(0, 0.1 * self.flexibility, self.genome.weights.shape)
            mask = np.random.random(self.genome.weights.shape) < 0.2
            self.genome.weights[mask] += noise[mask]
            self.genome.bias += np.random.normal(0, 0.05 * self.flexibility)

    def process(self, noise_vec, zone_base_cost, stress, prey_bonus):
        # Beregn koherens (respons på miljø)
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh 
        
        # The Hunter's Dilemma (v11.0 logic preserved)
        hunt_reward = prey_bonus * coh
        income = (coh * 0.3) + hunt_reward
        
        # Kostnad: Høy fleksibilitet er dyrt (krever mye energi å reparere struktur).
        # Høy stivhet (Alpha) er billig i drift, men farlig i endring.
        metamorphic_tax = 0.02 * self.flexibility 
        
        total_cost = zone_base_cost + stress + metamorphic_tax
        self.energy += income - total_cost
        
        self.age += 1
        self.update_flexibility() # Noden stivner litt mer for hvert steg
        
        if self.energy <= 0: self.alive = False
        return coh

class World:
    def __init__(self):
        self.zones = [Zone(i, s) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_flex = [[] for _ in self.zones] # Vi sporer nå systemets stivhet
        self.spawn_abiogenesis(50)
        self.global_noise_shift = np.zeros(CONFIG['DIMENSIONS'])

    def spawn_abiogenesis(self, count):
        for _ in range(count):
            g = Genome(np.random.uniform(-0.5,0.5,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def update_environment(self):
        # SESONG-ENDRINGER: Simulere "Black Swan" events.
        # Hvis systemet blir for stivt, vil en endring i 'noise shift' drepe de gamle.
        if self.gen % CONFIG['SEASON_LENGTH'] == 0 and self.gen > 0:
            # Endre vektoren bittelitt
            shift_magnitude = 0.2
            self.global_noise_shift += np.random.normal(0, shift_magnitude, CONFIG['DIMENSIONS'])
            print(f"--- ⚠️ MILJØSKIFTE (Gen {self.gen}): Gammel struktur straffes! ---")

    def cycle(self):
        self.update_environment()
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS']) + self.global_noise_shift
        
        # Abiogenesis i starten
        if self.gen < CONFIG['ABIOGENESIS_LIMIT']:
            if len(self.zones[0].population) < 100: self.spawn_abiogenesis(10)
        
        # Biomasse-oversikt for jakt
        biomass = {z.id: len(z.population) for z in self.zones}
        
        for z in self.zones:
            # Dynamisk kostnad
            zone_cost = 0.02 + (z.id * 0.05)
            
            # Stress (Carrying Capacity)
            curr = len(z.population)
            stress = max(0, (curr - CONFIG['CARRYING_CAPACITY']) * 0.01)

            # Prey Calculation
            prey_bonus = 0.0
            if z.id in TROPHIC_LINKS:
                prey_id = TROPHIC_LINKS[z.id]
                if biomass.get(prey_id, 0) > 20:
                    prey_bonus = 0.2  # Generøs bonus, men krever koherens

            # Input Vector for denne sonen
            reality = (base_noise * z.conf['noise']) + z.conf['bias']
            
            avg_flex_sum = 0
            active = 0
            
            for node in z.population:
                if node.alive:
                    node.mutate_structural() # Prøver å tilpasse seg
                    c = node.process(reality, zone_cost, stress, prey_bonus)
                    avg_flex_sum += node.flexibility
                    active += 1
            
            z.avg_flex = avg_flex_sum / active if active > 0 else 0
            
            # --- MIGRATION WITH MARKOV BLANKETS ---
            survivors = [n for n in z.population if n.alive]
            
            # Bare de som føler seg presset ELLER eventyrlystne (høy flex) migrerer
            for m in survivors:
                if random.random() < CONFIG['MIGRATION_RATE']:
                    direction = 1 if random.random() > 0.4 else -1 # Tendens oppover
                    target_id = z.id + direction
                    
                    if 0 <= target_id < len(self.zones):
                        target_zone = self.zones[target_id]
                        
                        # --- THE HINNEN EFFECT (Membrane Check) ---
                        # Sjekk 1: Har du energi til turen?
                        if m.energy < 3.0: continue 
                        
                        # Sjekk 2: Resonans (Frisston/Levin check)
                        # Hvis du skal OPP, må du matche sonens "barrier" krav.
                        # En kaotisk agent slipper ikke inn i et ordnet system.
                        if direction == 1:
                            if m.last_coh < target_zone.conf['barrier']:
                                # REJECTED BY MEMBRANE
                                m.energy -= 0.5 # Straff for å stange hodet i veggen
                                continue
                        
                        # Suksessfull migrasjon
                        z.population.remove(m)
                        m.zone_id = target_id
                        m.energy -= 1.0 # Kostnad ved overgang
                        target_zone.population.append(m)

        self.reproduce()
        self.gen += 1

    def reproduce(self):
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            # Sorter på energi. De rike får barn.
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            
            if not survivors: continue
            
            target = CONFIG['CARRYING_CAPACITY']
            curr = len(survivors)
            parents = survivors[:max(1, int(len(survivors)*0.4))] # Topp 40%
            
            while curr < target:
                parent = random.choice(parents)
                if parent.energy < 5.0: break
                
                # Fødsel: Barnet arver genomet, men starter med NY alder og FULL fleksibilitet
                # Dette er "Reset"-mekanismen som redder livet fra stivhet.
                cg = Genome(parent.genome.weights.copy(), parent.genome.bias)
                child = PhenotypeNode(cg, z.id) # Flexibility = 1.0
                
                parent.energy -= 2.0
                z.population.append(child)
                curr += 1

    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_flex[z.id].append(z.avg_flex)

    def print_status(self):
        if self.gen % 10 == 0:
            print(f"Gen {self.gen:<5} | ", end="")
            for z in self.zones:
                symbol = "🟢" if len(z.population) > 10 else "💀"
                # Vis også hvor "stivt" samfunnet er (F = Flexibility)
                print(f"{z.conf['name'][:3]}: {len(z.population):<3} (Flex:{z.avg_flex:.2f}) {symbol} | ", end="")
            print("")

class Zone:
    def __init__(self, id, setup):
        self.id = id
        self.conf = setup
        self.population = []
        self.avg_flex = 0

def run():
    w = World()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.4)
    
    print(f"Starter GTRCM v12.0: The Metamorphic Engine...")
    print("Observer hvordan 'Flexibility' synker før en kollaps (Season shift).")
    
    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        w.print_status()
        x_data.append(w.gen)
        
        # Plot 1: Biomasse
        ax1.clear()
        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=1.5)
        # Tegn vertikale linjer for sesong-skifter (Environmental Shocks)
        for i in range(0, w.gen, CONFIG['SEASON_LENGTH']):
            ax1.axvline(x=i, color='black', linestyle=':', alpha=0.3)
            
        ax1.set_title(f"Gen {w.gen}: Metamorfisk Stabilitet (Prikket linje = Miljøsjokk)")
        ax1.set_ylabel("Biomasse")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Fleksibilitet (Metamorfisk Kapasitet)
        ax2.clear()
        for z in w.zones:
            if w.history_flex[z.id]:
                ax2.plot(x_data, w.history_flex[z.id], label=f"{z.conf['name']} Flex", color=z.conf['color'], ls='-')
        ax2.set_title("Metamorfisk Kapasitet (Evne til endring)")
        ax2.set_ylabel("Avg Flexibility (0=Rigid, 1=Adaptiv)")
        ax2.set_ylim(0, 1.1)
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=1, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()