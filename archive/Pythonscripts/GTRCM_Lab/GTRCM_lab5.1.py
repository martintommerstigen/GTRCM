import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v5.1 NATURAL FLOW ---
# Endringslogg v5.1:
# - Soft Stress: Fjernet "stengte grenser". Erstattet med eksponentiell dødsrate.
#   Dette gir naturlige svingninger rundt 200 i stedet for en flat, kunstig linje.
# - Smart Migrasjon: Kun individer med HØY FITNESS (Koherens > 0.7) får vandre.
#   Dette hindrer "dumme" gener i å forurense den nye sonen (Land).
CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 200, 
    'MIGRATION_RATE': 0.02,   # Litt høyere rate, siden vi filterer hardere
    'MUTATION_RATE': 0.05,    # Litt høyere mutasjon for raskere tilpasning
    'STEPS_PER_FRAME': 20,    
    'INITIAL_ENERGY': 6.0     
}

# --- JORDENS HISTORIE ---
ZONES_SETUP = [
    # 1. URSUPPE
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.8, 'base_cost': 0.02, 'color': 'magenta'},
    
    # 2. HAVET
    {'name': '2. Hav',     'bias': 0.70, 'noise': 0.5, 'base_cost': 0.03, 'color': 'blue'},
    
    # 3. FJÆRA (Klekkeryggen)
    {'name': '3. Fjæra',   'bias': 0.50, 'noise': 0.4, 'base_cost': 0.03, 'color': 'cyan'},
    
    # 4. LAND (Smarting-klubben)
    # Bias 0.35: Krever tilpasning.
    # Noise 0.3: Stabilt miljø.
    # Smart Migrasjon vil sørge for at de som kommer hit allerede har gode forutsetninger.
    {'name': '4. Land',    'bias': 0.35, 'noise': 0.3, 'base_cost': 0.01, 'color': 'green'},
    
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
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age', 'last_coh']

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0
        self.last_coh = 0.0

    def process(self, noise_vec, zone_cost, population_stress):
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh # Lagrer fitness for migrasjons-sjekk
        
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
            # 1. EKSPOENTIELT STRESS (Soft Borders)
            # I stedet for en vegg, lager vi en bakke som blir brattere.
            current_pop = len(z.population)
            stress = 0.0
            if current_pop > CONFIG['CARRYING_CAPACITY']:
                ratio = current_pop / CONFIG['CARRYING_CAPACITY']
                # Stress øker kraftig hvis man går over grensen (10% over = mye stress)
                stress = (ratio - 1.0) * 0.1 
            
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

            # 3. SMART MIGRASJON (v5.1)
            survivors = [n for n in z.population if n.alive]
            
            # Dynamisk rate
            dynamic_rate = CONFIG['MIGRATION_RATE'] + (stress * 1.5)
            dynamic_rate = min(dynamic_rate, 0.4)

            num_migrants = int(len(survivors) * dynamic_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    # KRAV 1: Energi (Må ha matpakke)
                    if m.energy < CONFIG['INITIAL_ENERGY'] * 0.6:
                        continue

                    # KRAV 2: INTELLIGENS (Nytt i v5.1!)
                    # Du må forstå hvor du ER, før du får dra videre.
                    # Dette stopper "genetisk søppel" fra å spre seg.
                    if m.last_coh < 0.7:
                        continue 

                    direction = random.choice([-1, 1])
                    if z.id == 0: direction = 1
                    
                    if z.id == 3 and direction == 1:
                        if random.random() < 0.95:
                            continue 
                    
                    new_id = z.id + direction
                    if 0 <= new_id < len(self.zones):
                        # FJERNET HARD GRENSESJEKK HER.
                        # Vi stoler på at stresset (punkt 1) håndterer overbefolkning.
                        
                        z.population.remove(m)
                        m.zone_id = new_id
                        m.energy -= 2.0 # Kostnad for reisen
                        self.zones[new_id].population.append(m)

        self.evolve_generation()
        self.gen += 1

    def evolve_generation(self):
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            
            if not survivors: continue
            
            # Mykere mål for reproduksjon
            target = CONFIG['CARRYING_CAPACITY']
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
    
    print(f"Starter GTRCM v5.1: Natural Flow & Smart Migration...")

    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        x_data.append(w.gen)
        
        ax1.clear()
        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=1.5)
        ax1.set_title(f"Gen {w.gen}: Naturlig Populasjonsflyt")
        ax1.set_ylabel("Populasjon")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                lbl = f"{z.conf['name']}"
                ax2.plot(x_data, w.history_coh[z.id], label=lbl, color=z.conf['color'], ls='--', lw=1)
        ax2.set_title("Evolusjonær Kvalitet (Koherens)")
        ax2.set_ylim(0, 1.1)
        ax2.legend(loc='lower right', fontsize='small')
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=10, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()