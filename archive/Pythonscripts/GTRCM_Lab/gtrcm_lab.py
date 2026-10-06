import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
import time
from dataclasses import dataclass, field
from typing import List, Optional

# --- GTRCM KONFIGURASJON (NATURLOVENE) ---
CONFIG = {
    'DIMENSIONS': 64,           # Kompleksiteten i Betafeltet (R)
    'POPULATION_SIZE': 100,     # Antall noder i start-suppa
    'METABOLIC_COST': 0.05,     # Entropi-skatt per tidssteg (Prisen for å eksistere)
    'COHERENCE_REWARD': 0.15,   # Energigevinst ved vellykket projeksjon
    'MUTATION_RATE': 0.02,      # Hvor mye "Seeds" endrer seg per generasjon
    'GENERATION_LENGTH': 50,    # Hvor lenge en syklus varer før vi måler
    'ELITISM': 0.1              # Hvor mange prosent av de beste som overlever direkte
}

# --- LAG 0: DET RELASJONERENDE BETAFELTET (R) ---
class BetaField:
    """
    Representerer det uendelige plenum av støy.
    Dette er kilden. Den har ingen intensjon, bare data.
    """
    def __init__(self, dimensions):
        self.dimensions = dimensions

    def get_noise_vector(self):
        # Genererer en vektor av hvit støy (-1.0 til 1.0)
        return np.random.uniform(-1, 1, self.dimensions) - 0.1

# --- PROJEKSJONS-STRUKTUR (SEEDS) ---
@dataclass
class Genome:
    """
    Et Genome er et 'Seed'. Det er oppskriften på et filter.
    Det representerer nodens hypotese om virkeligheten.
    """
    weights: np.ndarray # Filteret som anvendes på støyen
    bias: float

    @staticmethod
    def random(dim):
        return Genome(
            weights=np.random.uniform(-1, 1, dim),
            bias=np.random.uniform(-0.1, 0.1)
        )

    def mutate(self):
        # Små endringer i filteret (Evolusjonær læring)
        mutation_noise = np.random.normal(0, 0.1, self.weights.shape)
        mask = np.random.random(self.weights.shape) < CONFIG['MUTATION_RATE']
        self.weights[mask] += mutation_noise[mask]
        
        if random.random() < CONFIG['MUTATION_RATE']:
            self.bias += np.random.normal(0, 0.05)

# --- LAG 3/4: PHENOTYPE NODE (AGENTEN) ---
class PhenotypeNode:
    """
    En agent som forsøker å projisere mening på støyen.
    """
    def __init__(self, genome: Genome, id: str):
        self.genome = genome
        self.id = id
        self.energy = 1.0  # Start-energi
        self.age = 0
        self.coherence_history = []
        self.alive = True

    def process_reality(self, noise_vector):
        if not self.alive:
            return 0

        # --- PROJEKSJONEN (P) ---
        # Vi gjør et prikkprodukt mellom støy og filter (Seed).
        # Høy verdi = Noden fant et mønster som matchet dens forventning.
        raw_perception = np.dot(noise_vector, self.genome.weights) + self.genome.bias
        
        # Normaliserer signalet (aktiveringsfunksjon - tanh for stabilitet)
        coherence = np.tanh(raw_perception)
        
        # --- TERMODYNAMIKK ---
        # Koherens (orden) gir energi. Eksistens koster energi.
        # Vi belønner ekstremverdier (både -1 og 1 er "struktur", 0 er kaos)
        absolute_coherence = abs(coherence)
        
        self.energy -= CONFIG['METABOLIC_COST']
        self.energy += absolute_coherence * CONFIG['COHERENCE_REWARD']
        
        self.coherence_history.append(absolute_coherence)
        self.age += 1

        if self.energy <= 0:
            self.alive = False
        
        return absolute_coherence

# --- OPERATØREN (GUD / SIMULATOREN) ---
class EvolutionaryEngine:
    def __init__(self):
        self.field = BetaField(CONFIG['DIMENSIONS'])
        self.population = [
            PhenotypeNode(Genome.random(CONFIG['DIMENSIONS']), f"Gen0_{i}") 
            for i in range(CONFIG['POPULATION_SIZE'])
        ]
        self.generation = 0
        self.best_coherence_log = []
        self.avg_coherence_log = []

    def run_cycle(self):
        """Kjører én tidsenhet i universet"""
        noise = self.field.get_noise_vector()
        cycle_coherences = []
        
        active_count = 0
        for node in self.population:
            if node.alive:
                c = node.process_reality(noise)
                cycle_coherences.append(c)
                active_count += 1
        
        return np.mean(cycle_coherences) if cycle_coherences else 0, active_count

    def evolve(self):
        """Seleksjons-operatøren (Dommedag & Gjenfødelse)"""
        # Filtrer ut døde noder
        survivors = [n for n in self.population if n.alive]
        
        # Sorter etter hvem som har mest energi (best tilpasning til projeksjon)
        survivors.sort(key=lambda x: x.energy, reverse=True)
        
        if not survivors:
            print("--- UTDDØELSE: SYSTEM RESET ---")
            self.__init__() # Restart hvis alle dør
            return

        # Loggføring
        avg_coherence = np.mean([np.mean(n.coherence_history[-50:]) for n in survivors])
        self.avg_coherence_log.append(avg_coherence)
        print(f"Gen {self.generation}: Pop={len(survivors)} | Top Energy={survivors[0].energy:.2f} | Avg Coherence={avg_coherence:.4f}")

        # --- REPRODUKSJON ---
        new_population = []
        
        # Elitisme: De aller beste lever videre uendret
        elite_count = int(CONFIG['POPULATION_SIZE'] * CONFIG['ELITISM'])
        for i in range(min(len(survivors), elite_count)):
            clone = PhenotypeNode(survivors[i].genome, f"Gen{self.generation+1}_Elite_{i}")
            clone.energy = 1.0 # Reset energi for ny runde
            new_population.append(clone)
            
        # Fyll resten med barn av de sterke (med mutasjon)
        while len(new_population) < CONFIG['POPULATION_SIZE']:
            parent = random.choice(survivors[:len(survivors)//2]) # Velg blant øvre 50%
            child_genome = Genome(parent.genome.weights.copy(), parent.genome.bias)
            child_genome.mutate()
            new_population.append(PhenotypeNode(child_genome, f"Gen{self.generation+1}_Child"))
            
        self.population = new_population
        self.generation += 1

# --- VISUALISERING (DASHBORDET) ---
def run_simulation():
    engine = EvolutionaryEngine()
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.4)
    
    # Data containers for plotting
    x_data, y_avg, y_pop = [], [], []
    
    print("Initializing GTRCM Lab...")
    print("Trykk Ctrl+C for å avslutte simuleringen.")

    def update(frame):
        # Kjør en 'årstid' av sykluser
        for _ in range(CONFIG['GENERATION_LENGTH']):
            engine.run_cycle()
        
        # Kjør evolusjon
        engine.evolve()
        
        # Oppdater data
        x_data.append(engine.generation)
        y_avg.append(engine.avg_coherence_log[-1])
        y_pop.append(len([n for n in engine.population if n.alive])) # Egentlig alltid pop_size etter evolve, men viser robusthet
        
        # Plot 1: Emergent Coherence
        ax1.clear()
        ax1.plot(x_data, y_avg, color='cyan', label='Emergent Coherence')
        ax1.set_title(f"GTRCM Layer 3: Koherens-evolusjon (Gen {engine.generation})")
        ax1.set_ylabel("Gjennomsnittlig Koherens (0-1)")
        ax1.grid(True, alpha=0.3)
        ax1.legend(loc='upper left')
        
        # Plot 2: Visualisering av 'Seeds' (Heatmap av beste nodes filter)
        ax2.clear()
        best_node = engine.population[0] # Listen er sortert etter evolve
        # Vi former vektene til et 8x8 grid for visualisering (hvis dim=64)
        seed_viz = best_node.genome.weights.reshape((8, 8))
        im = ax2.imshow(seed_viz, cmap='inferno', interpolation='nearest')
        ax2.set_title("Dominant Seed Structure (Beste Nodes Filter)")
        
        return ax1, ax2

    ani = FuncAnimation(fig, update, interval=100)
    plt.show()

if __name__ == "__main__":
    run_simulation()