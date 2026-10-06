import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v4.2 THE GREAT BARRIER ---
# Endringslogg v4.2:
# - Migrasjonskostnad: 3.0 (50% av energien!). Brutalt hinder.
# - Stress-faktor: Økt til 0.005 for å tvinge populasjonen ned mot 200.
# - Land Bias: Senket til 0.15. Det krever "geni-mutasjoner" for å overleve.
CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 200, 
    'MIGRATION_RATE': 0.01,   # Litt høyere rate, men høy kostnad filtrerer dem.
    'MUTATION_RATE': 0.04,    
    'STEPS_PER_FRAME': 20,    
    'INITIAL_ENERGY': 6.0     
}

# --- JORDENS HISTORIE: BARRIERENE ---
ZONES_SETUP = [
    # 1. URSUPPE
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.8, 'base_cost': 0.02, 'color': 'magenta'},
    
    # 2. HAVET
    {'name': '2. Hav',     'bias': 0.70, 'noise': 0.5, 'base_cost': 0.03, 'color': 'blue'},
    
    # 3. FJÆRA (Portvokteren)
    {'name': '3. Fjæra',   'bias': 0.50, 'noise': 0.4, 'base_cost': 0.03, 'color': 'cyan'},
    
    # 4. LAND (Det store filteret)
    # Bias 0.15: Et enormt hopp fra Fjæra (0.50). 
    # Cost 0.01: Paradis HVIS du overlever landgangen.
    {'name': '4. Land',    'bias': 0.15, 'noise': 0.4, 'base_cost': 0.01, 'color': 'green'},
    
    # 5. LUFT
    {'name': '5. Luft',    'bias': -0.10,'noise': 0.3, 'base_cost': 0.08, 'color': 'grey'}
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
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age']

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0

    def process(self, noise_vec, zone_cost, population_stress):
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        total_cost = zone_cost + population_stress
        self.energy += (coh * 0.4) - total_cost
        if self.energy <= 0: self.alive = False
        return coh

class World:
    def __init__(self):
        self.zones = [Zone(i, s) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        
        for _ in range(50):
            g = Genome(np.random.uniform(-0.5,0.5,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def cycle(self):
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        
        for z in self.zones:
            # 1. Stress (Malthusiansk sjokk - v4.2)
            current_pop = len(z.population)
            stress = 0.0
            if current_pop > CONFIG['CARRYING_CAPACITY']:
                overpopulation = current_pop - CONFIG['CARRYING_CAPACITY']
                # Økt fra 0.002 til 0.005 for å drepe overskuddet raskere
                stress = overpopulation * 0.005 
            
            # 2. Prosesser Liv
            reality = (base_noise * z.conf['noise']) + z.conf['bias']
            avg_coh_sum = 0
            active = 0
            for node in z.population:
                if node.alive:
                    c = node.process(reality, z.conf['base_cost'], stress)
                    avg_coh_sum += c
                    active += 1
            z.avg_coh = (avg_coh_sum / active) if active > 0 else 0

            # 3. MIGRASJON (The Death Zone)
            survivors = [n for n in z.population if n.alive]
            
            dynamic_rate = CONFIG['MIGRATION_RATE'] + (stress * 2.0)
            dynamic_rate = min(dynamic_rate, 0.3)

            num_migrants = int(len(survivors) * dynamic_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    # KRAV: Må ha nesten full tank for å reise
                    if m.energy < CONFIG['INITIAL_ENERGY'] * 0.8:
                        continue

                    direction = random.choice([-1, 1])
                    if z.id == 0: direction = 1
                    
                    # Velcro/Gravity Land
                    if z.id == 3 and direction == 1:
                        if random.random() < 0.95:
                            continue 
                    
                    new_id = z.id + direction
                    if 0 <= new_id < len(self.zones):
                        z.population.remove(m)
                        m.zone_id = new_id
                        
                        # V4.2 ENDRING: Dødelig kostnad
                        # 3.0 energi er halve livet.
                        m.energy -= 3.0 
                        
                        self.zones[new_id].population.append(m)

        self.evolve_generation()
        self.gen += 1

    def evolve_generation(self):
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            
            if not survivors: continue
            
            target = min(len(survivors) * 2, CONFIG['CARRYING_CAPACITY'] * 1.5)
            curr = len(survivors)
            while curr < target:
                parent = random.choice(survivors[:max(1, len(survivors)//2)])
                cg = Genome(parent.genome.weights.copy(), parent.genome.bias)
                cg.mutate()
                z.population.append(PhenotypeNode(cg, z.id))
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
    
    print(f"Starter GTRCM v4.2: The Great Barrier...")

    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        x_data.append(w.gen)
        
        ax1.clear()
        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        ax1.set_title(f"Gen {w.gen}: Historisk Utvikling (Barriere: Cost 3.0)")
        ax1.set_ylabel("Populasjon (Target: 200)")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                lbl = f"{z.conf['name']} (Bias: {z.conf['bias']})"
                ax2.plot(x_data, w.history_coh[z.id], label=lbl, color=z.conf['color'], ls='--', lw=1)
        ax2.set_title("Tilpasning (Koherens)")
        ax2.set_ylim(0, 1.1)
        ax2.legend(loc='lower right', fontsize='small')
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=10, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()