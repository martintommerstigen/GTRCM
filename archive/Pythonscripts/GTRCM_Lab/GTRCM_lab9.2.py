import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v9.2 THERMODYNAMIC LADDER & VALVE ---
# Endringslogg v9.2:
# - ONE-WAY VALVE: Ingen får lov til å migrere 'ned' til Sone 0. 
#   Dette stopper "selvmordsturismen" og garanterer at Ursuppa dør ut.
# - THERMODYNAMIC LADDER: Kostnad beregnes matematisk basert på Sone ID.
#   Sone 4 (Luft) blir dyrt. Sone 0 (Suppa) blir giftig etter tidsfristen.
CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 250, 
    'ABIOGENESIS_LIMIT': 400, 
    'MIGRATION_RATE': 0.02,   
    'MUTATION_RATE': 0.015,   
    'STEPS_PER_FRAME': 10,    
    'INITIAL_ENERGY': 6.0     
}

ZONES_SETUP = [
    # Fysikken styres nå av formler, men vi beholder farger og bias her.
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.8, 'color': 'magenta'},
    {'name': '2. Hav',     'bias': 0.70, 'noise': 0.5, 'color': 'blue'},
    {'name': '3. Fjæra',   'bias': 0.50, 'noise': 0.3, 'color': 'cyan'},
    {'name': '4. Land',    'bias': 0.30, 'noise': 0.1, 'color': 'green'},
    {'name': '5. Luft',    'bias': -0.15,'noise': 0.05,'color': 'grey'}
]

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

    def mutate(self):
        if random.random() < CONFIG['MUTATION_RATE']:
            noise = np.random.normal(0, 0.15, self.weights.shape)
            mask = np.random.random(self.weights.shape) < 0.15
            self.weights[mask] += noise[mask]
            self.bias += np.random.normal(0, 0.05)

class PhenotypeNode:
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age', 'last_coh']

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0
        self.last_coh = 0.0

    def process(self, noise_vec, zone_base_cost, population_stress):
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh 
        
        total_cost = zone_base_cost + population_stress
        self.energy += (coh * 0.4) - total_cost
        
        if self.energy <= 0: self.alive = False
        return coh

class World:
    def __init__(self):
        self.zones = [Zone(i, s) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        self.spawn_abiogenesis(50)
        self.soup_toxicity = 0.0

    def spawn_abiogenesis(self, count):
        for _ in range(count):
            g = Genome(np.random.uniform(-0.5,0.5,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def cycle(self):
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        
        # --- MILJØ-DYNAMIKK ---
        # 1. Ursuppa blir giftig
        if self.gen > CONFIG['ABIOGENESIS_LIMIT']:
            self.soup_toxicity += 0.001 # Raskere giftighet enn sist!

        # 2. Abiogenese stopper
        if self.gen < CONFIG['ABIOGENESIS_LIMIT']:
            if len(self.zones[0].population) < 100:
                self.spawn_abiogenesis(10)
        
        for z in self.zones:
            # BEREGN KOSTNAD (THE LADDER)
            # Basis kostnad øker oppover i systemet.
            # Sone 1: 0.02
            # Sone 4: 0.17 (+0.05 per trinn)
            zone_cost = 0.02 + (z.id * 0.05)
            
            # Sone 0 er spesialtilfelle: Billig først, så dødelig.
            if z.id == 0:
                zone_cost = 0.01 + self.soup_toxicity

            # Stress
            current_pop = len(z.population)
            stress = 0.0
            if current_pop > CONFIG['CARRYING_CAPACITY']:
                ratio = current_pop / CONFIG['CARRYING_CAPACITY']
                stress = (ratio - 1.0) * 0.2
            
            # Prosesser Liv
            reality = (base_noise * z.conf['noise']) + z.conf['bias']
            avg_coh_sum = 0
            active = 0
            
            for node in z.population:
                if node.alive:
                    c = node.process(reality, zone_cost, stress)
                    avg_coh_sum += c
                    active += 1
            z.avg_coh = (avg_coh_sum / active) if active > 0 else 0

            # Migrasjon
            survivors = [n for n in z.population if n.alive]
            mig_rate = CONFIG['MIGRATION_RATE'] + (stress * 1.0)
            mig_rate = min(mig_rate, 0.3)
            
            if z.id == 0 and self.soup_toxicity > 0.05:
                mig_rate = 0.8 # Flykt!

            num_migrants = int(len(survivors) * mig_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    if m.energy < CONFIG['INITIAL_ENERGY'] * 0.5: continue
                    if m.last_coh < 0.5: continue

                    direction = random.choice([-1, 1])
                    if z.id == 0: direction = 1 
                    
                    new_id = z.id + direction
                    
                    # --- THE VALVE: INGEN ADGANG TIL URSUPPA ---
                    if new_id == 0: 
                        continue # Stopp! Du får ikke svømme tilbake til fortiden.
                    
                    # Tyngdekraft
                    if direction == 1:
                        difficulty = 0.1 + (z.id * 0.15)
                        if random.random() < difficulty:
                            continue

                    if 0 <= new_id < len(self.zones):
                        z.population.remove(m)
                        m.zone_id = new_id
                        m.energy -= 1.5 
                        self.zones[new_id].population.append(m)

        self.evolve_generation()
        self.gen += 1

    def evolve_generation(self):
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            
            if not survivors: continue
            
            target = CONFIG['CARRYING_CAPACITY']
            curr = len(survivors)
            parents = survivors[:max(1, len(survivors)//2)]
            
            while curr < target:
                parent = random.choice(parents)
                required_energy = 4.0 + (z.id * 0.5) 
                if parent.energy < required_energy: break 
                
                cg = Genome(parent.genome.weights.copy(), parent.genome.bias)
                cg.mutate()
                child = PhenotypeNode(cg, z.id)
                parent.energy -= 1.0 
                z.population.append(child)
                curr += 1

    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_coh[z.id].append(z.avg_coh)

class Zone:
    def __init__(self, id, setup):
        self.id = id
        self.conf = setup
        self.population = []
        self.avg_coh = 0

def run():
    w = World()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.3)
    
    print(f"Starter GTRCM v9.2: Stengte Grenser & Termodynamikk...")
    
    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        x_data.append(w.gen)
        
        ax1.clear()
        ax1.axvline(x=CONFIG['ABIOGENESIS_LIMIT'], color='red', linestyle=':', alpha=0.5)

        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        
        ax1.set_title(f"Gen {w.gen}: Enveis-evolusjon (Ursuppa dør)")
        ax1.set_ylabel("Populasjon")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                lbl = f"{z.conf['name']}"
                ax2.plot(x_data, w.history_coh[z.id], label=lbl, color=z.conf['color'], ls='--', lw=1)
        ax2.set_title("Evolusjonær Kvalitet (Høyere krav i toppen)")
        ax2.set_ylim(0, 1.1)
        ax2.legend(loc='lower right', fontsize='small')
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=10, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()