import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass, field

# --- GTRCM CONFIGURATION ---
CONFIG = {
    'DIMENSIONS': 64,
    'ZONE_CAPACITY': 150,     # Max antall noder per sone (Carrying Capacity)
    'MIGRATION_RATE': 0.15,   # Sannsynlighet for å vandre til nabosone
    'MUTATION_RATE': 0.03,
    'GEN_LENGTH': 20,         # Raskere sykluser for å se spredning
    'INITIAL_ENERGY': 10.0     # Startkapital
}

# --- DEFINISJON AV VERDEN (GEOGRAFI) ---
# Her definerer vi vanskelighetsgraden i hver sone
ZONES_SETUP = [
    {'name': 'Ursuppe (Easy)',  'bias': 0.5,  'noise_level': 0.5, 'color': 'green'},
    {'name': 'Stranden (Med)',  'bias': 0.25,  'noise_level': 0.6, 'color': 'cyan'},
    {'name': 'Fastland (Hard)', 'bias': -0.1, 'noise_level': 0.8, 'color': 'orange'},
    {'name': 'Dødssone (Ext)',  'bias': -0.5, 'noise_level': 1.0, 'color': 'red'}
]

# --- BASIS STRUKTURER ---
@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

    @staticmethod
    def random(dim):
        return Genome(np.random.uniform(-1, 1, dim), np.random.uniform(-0.1, 0.1))

    def mutate(self):
        mask = np.random.random(self.weights.shape) < CONFIG['MUTATION_RATE']
        self.weights[mask] += np.random.normal(0, 0.2, self.weights.shape)[mask] # Sterkere mutasjon

class PhenotypeNode:
    def __init__(self, genome: Genome, zone_id: int):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id # Hvor bor jeg?
        self.age = 0

    def process_reality(self, noise_vector, metabolic_cost):
        if not self.alive: return 0
        # Projeksjon
        perception = np.tanh(np.dot(noise_vector, self.genome.weights) + self.genome.bias)
        coherence = abs(perception)
        
        # Energi-regnskap (Hardere soner koster mer?)
        self.energy -= metabolic_cost
        self.energy += coherence * 0.2 # Reward
        
        if self.energy <= 0: self.alive = False
        self.age += 1
        return coherence

# --- GEOGRAFISK MOTOR ---
class Zone:
    def __init__(self, id, setup):
        self.id = id
        self.name = setup['name']
        self.bias = setup['bias']
        self.noise_amp = setup['noise_level']
        self.color = setup['color']
        self.population = []
        self.avg_coherence = 0

    def get_reality(self):
        # Hver sone har sin egen "Sannhet" (Bias) og "Kaos" (Noise Level)
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        return (base_noise * self.noise_amp) + self.bias

class WorldEngine:
    def __init__(self):
        self.zones = [Zone(i, setup) for i, setup in enumerate(ZONES_SETUP)]
        self.generation = 0
        
        # Start liv KUN i sone 0 (Ursuppa)
        for _ in range(50):
            self.zones[0].population.append(PhenotypeNode(Genome.random(CONFIG['DIMENSIONS']), 0))

        # Loggdata
        self.pop_history = [[] for _ in self.zones] # Liste av lister for hver sone
        self.coh_history = [[] for _ in self.zones]

    def run_cycle(self):
        # 1. Livsprosess i hver sone
        for zone in self.zones:
            reality = zone.get_reality()
            # Hardere soner koster mer energi å leve i
            cost = 0.05 + (zone.id * 0.02) 
            
            zone_coherences = []
            for node in zone.population:
                if node.alive:
                    c = node.process_reality(reality, cost)
                    zone_coherences.append(c)
            
            zone.avg_coherence = np.mean(zone_coherences) if zone_coherences else 0

        # 2. Migrasjon (Diffusjon)
        self.handle_migration()

    def handle_migration(self):
        for zone in self.zones:
            # Sjekk overbefolkning
            living_pop = [n for n in zone.population if n.alive]
            
            # Hvis fullt, tving noen ut
            if len(living_pop) > CONFIG['ZONE_CAPACITY']:
                # De svakeste dør kanskje, men noen EVENTYRERE drar til naboen
                num_migrants = int(len(living_pop) * CONFIG['MIGRATION_RATE'])
                potential_migrants = random.sample(living_pop, num_migrants)
                
                for migrant in potential_migrants:
                    # Kan gå venstre (lettere) eller høyre (vanskeligere)
                    direction = random.choice([-1, 1])
                    new_id = zone.id + direction
                    
                    # Sjekk om ny sone finnes (kan ikke gå utenfor kartet)
                    if 0 <= new_id < len(self.zones):
                        zone.population.remove(migrant)
                        migrant.zone_id = new_id
                        migrant.energy -= 0.1 # Det koster å reise
                        self.zones[new_id].population.append(migrant)

    def evolve(self):
        for zone in self.zones:
            survivors = [n for n in zone.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            
            # Lokal logg
            self.pop_history[zone.id].append(len(survivors))
            self.coh_history[zone.id].append(zone.avg_coherence)
            
            # Hvis sonen er tom, hopp over
            if not survivors:
                zone.population = []
                continue

            new_pop = []
            # Elitisme (Behold de lokale kongene)
            elite_count = min(len(survivors), 10)
            for i in range(elite_count):
                clone = PhenotypeNode(survivors[i].genome, zone.id)
                new_pop.append(clone)
            
            # Reproduksjon (Fyll opp til max capacity hvis mat finnes)
            # Her simulerer vi at de kun får barn hvis det er plass
            target_pop = min(len(survivors) * 2, CONFIG['ZONE_CAPACITY'])
            
            while len(new_pop) < target_pop:
                parent = random.choice(survivors[:len(survivors)//2])
                child_genome = Genome(parent.genome.weights.copy(), parent.genome.bias)
                child_genome.mutate()
                new_pop.append(PhenotypeNode(child_genome, zone.id))
            
            zone.population = new_pop
        
        self.generation += 1
        print(f"Gen {self.generation}: Pop Dist: {[len(z.population) for z in self.zones]}")

# --- VISUALISERING ---
def run_simulation():
    engine = WorldEngine()
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.4)
    
    print("--- GTRCM v3.0: THE WORLD BUILDER ---")
    print("Observer hvordan livet sprer seg fra Ursuppa (Grønn) til Dødssonen (Rød).")

    x_data = []

    def update(frame):
        for _ in range(CONFIG['GEN_LENGTH']):
            engine.run_cycle()
        engine.evolve()
        x_data.append(engine.generation)
        
        # Plot 1: Populasjon (Kolonisering)
        ax1.clear()
        for i, zone in enumerate(engine.zones):
            if len(engine.pop_history[i]) > 0:
                ax1.plot(x_data, engine.pop_history[i], label=f"{zone.name}", color=zone.color, linewidth=2)
        ax1.set_title("Artenes Utbredelse (Populasjon per Sone)")
        ax1.set_ylabel("Antall Individer")
        ax1.legend(loc='upper left')
        ax1.grid(True, alpha=0.3)
        
        # Plot 2: Intelligens (Koherens per Sone)
        ax2.clear()
        for i, zone in enumerate(engine.zones):
            if len(engine.coh_history[i]) > 0:
                ax2.plot(x_data, engine.coh_history[i], label=f"Bias: {zone.bias}", color=zone.color, linestyle='--')
        ax2.set_title("Lokal Tilpasning (Koherens)")
        ax2.set_ylabel("Fitness (0-1)")
        ax2.set_ylim(0, 1.1)
        ax2.legend(loc='lower right')
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=100)
    plt.show()

if __name__ == "__main__":
    run_simulation()