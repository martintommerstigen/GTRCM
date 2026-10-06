import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION (THE LAWS OF PHYSICS) ---
CONFIG = {
    'DIMENSIONS': 64,           
    'POPULATION_SIZE': 1000,     
    'METABOLIC_COST': 0.05,     
    'COHERENCE_REWARD': 0.15,   
    'MUTATION_RATE': 0.02,      
    'GENERATION_LENGTH': 50,
    'ELITISM': 0.1,
    'NOISE_BIAS': -0.8  # <--- HER STYRER DU MILJØET (0.0, 0.5, -0.1)
}

# --- LAG 0: DET RELASJONERENDE BETAFELTET (R) ---
class BetaField:
    def __init__(self, dimensions):
        self.dimensions = dimensions

    def get_noise_vector(self):
        # Genererer støy + biasen definert i config
        noise = np.random.uniform(-1, 1, self.dimensions)
        return noise + CONFIG['NOISE_BIAS']

# --- PROJEKSJONS-STRUKTUR (SEEDS) ---
@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

    @staticmethod
    def random(dim):
        return Genome(
            weights=np.random.uniform(-1, 1, dim),
            bias=np.random.uniform(-0.1, 0.1)
        )

    def mutate(self):
        mutation_noise = np.random.normal(0, 0.1, self.weights.shape)
        mask = np.random.random(self.weights.shape) < CONFIG['MUTATION_RATE']
        self.weights[mask] += mutation_noise[mask]
        
        if random.random() < CONFIG['MUTATION_RATE']:
            self.bias += np.random.normal(0, 0.05)

# --- LAG 3/4: PHENOTYPE NODE ---
class PhenotypeNode:
    def __init__(self, genome: Genome, id: str):
        self.genome = genome
        self.id = id
        self.energy = 10.0 
        self.alive = True
        self.coherence_history = []

    def process_reality(self, noise_vector):
        if not self.alive: return 0
        
        # Projeksjon
        raw_perception = np.dot(noise_vector, self.genome.weights) + self.genome.bias
        coherence = np.tanh(raw_perception)
        absolute_coherence = abs(coherence)
        
        # Termodynamikk
        self.energy -= CONFIG['METABOLIC_COST']
        self.energy += absolute_coherence * CONFIG['COHERENCE_REWARD']
        self.coherence_history.append(absolute_coherence)
        
        if self.energy <= 0: self.alive = False
        return absolute_coherence

# --- OPERATØREN ---
class EvolutionaryEngine:
    def __init__(self):
        self.field = BetaField(CONFIG['DIMENSIONS'])
        self.population = [
            PhenotypeNode(Genome.random(CONFIG['DIMENSIONS']), f"Gen0_{i}") 
            for i in range(CONFIG['POPULATION_SIZE'])
        ]
        self.generation = 0
        
        # LOGG-DATA
        self.avg_coherence_log = []
        self.input_mean_log = [] # Hva var gjennomsnittet av støyen?
        self.diversity_log = []  # Hvor forskjellige er nodene?

    def run_cycle(self):
        noise = self.field.get_noise_vector()
        input_avg = np.mean(noise) # Måler "temperaturen" i Betafeltet
        
        cycle_coherences = []
        for node in self.population:
            if node.alive:
                c = node.process_reality(noise)
                cycle_coherences.append(c)
        
        # Vi returnerer snittet av input-støyen for logging
        return (np.mean(cycle_coherences) if cycle_coherences else 0), input_avg

    def evolve(self):
        survivors = [n for n in self.population if n.alive]
        survivors.sort(key=lambda x: x.energy, reverse=True)
        
        if not survivors:
            print("--- UTDDØELSE ---")
            self.__init__()
            return

        # 1. Logg Output (Koherens)
        avg_coh = np.mean([np.mean(n.coherence_history[-50:]) for n in survivors])
        self.avg_coherence_log.append(avg_coh)

        # 2. Logg Input (Betafelt snitt siste periode - lagres i run_cycle loopen midlertidig)
        # For enkelhets skyld plotter vi dette i update-funksjonen, men vi kan beregne diversitet her:
        
        # 3. Beregn Genetisk Diversitet (Standardavviket til vektene i populasjonen)
        # Hvis alle har samme vekter (clones), er std = 0.
        all_weights = np.array([n.genome.weights for n in survivors])
        diversity = np.mean(np.std(all_weights, axis=0))
        self.diversity_log.append(diversity)

        print(f"Gen {self.generation}: Pop={len(survivors)} | Coh={avg_coh:.3f} | Div={diversity:.4f}")

        # Reproduksjon
        new_population = []
        elite_count = int(CONFIG['POPULATION_SIZE'] * CONFIG['ELITISM'])
        
        for i in range(min(len(survivors), elite_count)):
            clone = PhenotypeNode(survivors[i].genome, f"Gen{self.generation+1}_E")
            clone.energy = 1.0
            new_population.append(clone)
            
        while len(new_population) < CONFIG['POPULATION_SIZE']:
            parent = random.choice(survivors[:len(survivors)//2])
            child_genome = Genome(parent.genome.weights.copy(), parent.genome.bias)
            child_genome.mutate()
            new_population.append(PhenotypeNode(child_genome, f"Gen{self.generation+1}_C"))
            
        self.population = new_population
        self.generation += 1

# --- VISUALISERING ---
def run_simulation():
    engine = EvolutionaryEngine()
    
    # 3 Plotter nå!
    fig, (ax1, ax3, ax2) = plt.subplots(3, 1, figsize=(10, 10), height_ratios=[2, 1, 2])
    plt.subplots_adjust(hspace=0.5)
    
    # Print start-info til konsollen
    print(f"{'='*40}")
    print(f"GTRCM ANALYST ENGINE v2.0 STARTED")
    print(f"{'='*40}")
    for key, val in CONFIG.items():
        print(f"{key.ljust(20)}: {val}")
    print(f"{'='*40}")

    x_data, y_coh, y_div, y_input = [], [], [], []

    def update(frame):
        input_accum = []
        for _ in range(CONFIG['GENERATION_LENGTH']):
            _, inp = engine.run_cycle()
            input_accum.append(inp)
        
        engine.evolve()
        
        x_data.append(engine.generation)
        y_coh.append(engine.avg_coherence_log[-1])
        y_div.append(engine.diversity_log[-1])
        y_input.append(np.mean(input_accum)) # Snitt av input-støyen denne generasjonen
        
        # Plot 1: Koherens vs Input
        ax1.clear()
        ax1.plot(x_data, y_coh, color='cyan', label='Emergent Coherence (Output)')
        # Vi plotter også input-støyen (skalert) for å se korrelasjon
        ax1.plot(x_data, y_input, color='gray', linestyle='--', alpha=0.5, label='Noise Input Mean')
        ax1.set_title(f"Gen {engine.generation}: Coherence vs Reality Bias ({CONFIG['NOISE_BIAS']})")
        ax1.set_ylabel("Value")
        ax1.set_ylim(-1.0, 1.0)
        ax1.legend(loc='lower right')
        ax1.grid(True, alpha=0.2)
        
        # Plot 3 (Ny): Genetisk Diversitet
        ax3.clear()
        ax3.plot(x_data, y_div, color='magenta', label='Genetic Diversity')
        ax3.set_ylabel("Variance")
        ax3.set_title("Evolusjonær Helse (Diversitet)")
        ax3.grid(True, alpha=0.2)
        if len(y_div) > 0:
            ax3.text(x_data[-1], y_div[-1], f"{y_div[-1]:.4f}", color='magenta')

        # Plot 2: Heatmap
        ax2.clear()
        if engine.population:
            best_node = engine.population[0]
            seed_viz = best_node.genome.weights.reshape((8, 8))
            im = ax2.imshow(seed_viz, cmap='inferno', interpolation='nearest')
            ax2.set_title(f"Dominant Seed (Best Node View)")
        
        return ax1, ax2, ax3

    ani = FuncAnimation(fig, update, interval=50)
    plt.show()

if __name__ == "__main__":
    run_simulation()