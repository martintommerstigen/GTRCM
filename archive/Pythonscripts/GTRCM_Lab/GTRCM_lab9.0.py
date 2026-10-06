import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v9.0 THE GENESIS ---
# Endringslogg v9.0:
# - ABIOGENESIS_LIMIT: 400. Etter dette stopper produksjonen i Ursuppa.
# - UNIFIED PHYSICS: Ingen særregler for soner. Kostnadene øker gradvis.
# - EGG-REPRODUKSJON: Organismene må være sunne (Energy > 4.0) for å få barn.
#   Dette betyr at en sulten befolkning dør ut. Ingen "gratis" barn.
CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 250, 
    'ABIOGENESIS_LIMIT': 400, # Her stenger kranen!
    'MIGRATION_RATE': 0.02,   
    'MUTATION_RATE': 0.015,   
    'STEPS_PER_FRAME': 10,    # Litt raskere for å se historien
    'INITIAL_ENERGY': 6.0     
}

# --- JORDENS HISTORIE: DEN NATURLIGE TRAPPEN ---
ZONES_SETUP = [
    # 0. URSUPPE (Kilden - dør etter Gen 400)
    # Høy støy, men billig. Lett å starte, men ingen fremtid her.
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.8, 'base_cost': 0.015, 'color': 'magenta'},
    
    # 1. HAVET (Det første håpet)
    # Må være beboelig nok til å ta imot flyktningene fra suppa.
    {'name': '2. Hav',     'bias': 0.70, 'noise': 0.5, 'base_cost': 0.02, 'color': 'blue'},
    
    # 2. FJÆRA (Filteret)
    {'name': '3. Fjæra',   'bias': 0.50, 'noise': 0.4, 'base_cost': 0.025, 'color': 'cyan'},
    
    # 3. LAND (Målet)
    {'name': '4. Land',    'bias': 0.30, 'noise': 0.2, 'base_cost': 0.03, 'color': 'green'},
    
    # 4. LUFT (Drømmen)
    # Negativ bias + kostnad. Kun for eliten.
    {'name': '5. Luft',    'bias': -0.10,'noise': 0.1, 'base_cost': 0.06, 'color': 'grey'}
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
        self.last_coh = coh 
        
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
        # Vi starter med en liten "seed" i Ursuppa
        self.spawn_abiogenesis(50)

    def spawn_abiogenesis(self, count):
        for _ in range(count):
            g = Genome(np.random.uniform(-0.5,0.5,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def cycle(self):
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        
        # 0. ABIOGENESE-SJEKK
        # Kun Ursuppa (Sone 0) får nytt liv utenfra, og KUN før tidsfristen.
        if self.gen < CONFIG['ABIOGENESIS_LIMIT']:
            # Pumper inn litt nytt liv for å holde gryta kokende i starten
            if len(self.zones[0].population) < 100:
                self.spawn_abiogenesis(10)
        
        for z in self.zones:
            # 1. Stress (Malthus)
            current_pop = len(z.population)
            stress = 0.0
            if current_pop > CONFIG['CARRYING_CAPACITY']:
                ratio = current_pop / CONFIG['CARRYING_CAPACITY']
                stress = (ratio - 1.0) * 0.2
            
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

            # 3. MIGRASJON
            survivors = [n for n in z.population if n.alive]
            
            # Dynamisk migrasjon basert på trykk
            mig_rate = CONFIG['MIGRATION_RATE'] + (stress * 1.0)
            mig_rate = min(mig_rate, 0.3)

            num_migrants = int(len(survivors) * mig_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    # Må ha energi for å reise
                    if m.energy < CONFIG['INITIAL_ENERGY'] * 0.5: continue

                    direction = random.choice([-1, 1])
                    if z.id == 0: direction = 1 # Kan kun rømme OPP fra ursuppa
                    
                    # Tyngdekraften gjelder overalt nå (vanskeligere å gå opp enn ned)
                    if direction == 1:
                        # Sone 0->1: Lett (20% fail)
                        # Sone 1->2: Medium (40% fail)
                        # Sone 2->3: Hard (60% fail)
                        # Sone 3->4: Ultra (90% fail)
                        difficulty = 0.2 + (z.id * 0.2)
                        if random.random() < difficulty:
                            continue

                    new_id = z.id + direction
                    if 0 <= new_id < len(self.zones):
                        z.population.remove(m)
                        m.zone_id = new_id
                        m.energy -= 1.5 # Standard reisekostnad
                        self.zones[new_id].population.append(m)

        self.evolve_generation()
        self.gen += 1

    def evolve_generation(self):
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            # Sortering: De med mest energi (best tilpasset) får reprodusere først
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            
            if not survivors: continue
            
            # REPRODUKSJON: "Survival of the fittest"
            # Man må ha overskudd for å lage barn.
            target = CONFIG['CARRYING_CAPACITY']
            curr = len(survivors)
            
            # Kun de beste 50% får prøve å få barn
            parents = survivors[:max(1, len(survivors)//2)]
            
            while curr < target:
                parent = random.choice(parents)
                
                # SJEKK: Har forelderen råd?
                if parent.energy < 4.0: 
                    # Ingen barn hvis foreldrene sulter! 
                    # Dette er kritisk for å unngå "zombie-eksplosjoner"
                    break 

                cg = Genome(parent.genome.weights.copy(), parent.genome.bias)
                cg.mutate()
                # Barnet får start-energi, forelderen mister litt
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
    
    print(f"Starter GTRCM v9.0: The Genesis Experiment...")
    print(f"MERK: Ursuppa (Magenta) vil slutte å produsere liv etter Gen {CONFIG['ABIOGENESIS_LIMIT']}.")
    print(f"Hvis Havet (Blå) er tomt da, dør simuleringen.")

    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        x_data.append(w.gen)
        
        ax1.clear()
        
        # Markør for når Abiogenese stopper
        ax1.axvline(x=CONFIG['ABIOGENESIS_LIMIT'], color='red', linestyle=':', alpha=0.5, label='Abiogenese Slutt')

        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        
        ax1.set_title(f"Gen {w.gen}: Livets Historie (Ursuppa tørker inn)")
        ax1.set_ylabel("Populasjon")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                lbl = f"{z.conf['name']}"
                ax2.plot(x_data, w.history_coh[z.id], label=lbl, color=z.conf['color'], ls='--', lw=1)
        ax2.set_title("Evolusjonær Kvalitet")
        ax2.set_ylim(0, 1.1)
        ax2.legend(loc='lower right', fontsize='small')
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=10, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()