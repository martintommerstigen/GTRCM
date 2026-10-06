import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: EARTH SIMULATION ---
CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 200, # Den "myke" grensen for mat
    'MIGRATION_RATE': 0.05,   # Naturlig vandring (lav)
    'MUTATION_RATE': 0.04,
    'STEPS_PER_FRAME': 20,    
    'INITIAL_ENERGY': 6.0
}

# --- JORDENS HISTORIE (ZONES) ---
# Vi simulerer tap av gratis energi jo lenger opp du kommer.
ZONES_SETUP = [
    # 1. URSUPPE: Hydrotermiske skorsteiner. Masse energi, mye støy.
    {'name': '1. Ursuppe', 'bias': 0.85, 'noise': 0.8, 'base_cost': 0.02, 'color': 'magenta'},
    
    # 2. HAVET: Mindre gratis energi, men stabilt miljø (lavere støy).
    {'name': '2. Hav',     'bias': 0.60, 'noise': 0.5, 'base_cost': 0.03, 'color': 'blue'},
    
    # 3. FJÆRA (Tidal): Brutal overgang. Høy støy (bølger/tørke).
    {'name': '3. Fjæra',   'bias': 0.50, 'noise': 0.4, 'base_cost': 0.03, 'color': 'cyan'},
    
    # 4. LAND: Tyngdekraften slår inn. Negativ bias (krever arbeid).
    {'name': '4. Land',    'bias': 0.60,'noise': 0.4, 'base_cost': 0.01, 'color': 'green'},
    
    # 5. LUFT: Kun for eliten. Ekstrem kostnad, men lite støy (god sikt).
    {'name': '5. Luft',    'bias': -0.05,'noise': 0.3, 'base_cost': 0.08, 'color': 'grey'}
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
        # GTRCM Kjerne:
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        
        # Økologisk Balanse:
        # Kostnad = Basis (Biologi) + Stress (Overbefolkning)
        total_cost = zone_cost + population_stress
        
        # Gevinst
        self.energy += (coh * 0.4) - total_cost
        
        if self.energy <= 0: self.alive = False
        return coh

class World:
    def __init__(self):
        self.zones = [Zone(i, s) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        
        # Startskudd: Liv oppstår KUN i Ursuppa
        for _ in range(50):
            g = Genome(np.random.uniform(-0.5,0.5,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def cycle(self):
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        
        for z in self.zones:
            # 1. Beregn Økologisk Stress (Malthus)
            current_pop = len(z.population)
            stress = 0.0
            if current_pop > CONFIG['CARRYING_CAPACITY']:
                # For hver node over grensen, blir livet litt hardere for ALLE
                overpopulation = current_pop - CONFIG['CARRYING_CAPACITY']
                stress = overpopulation * 0.002 
            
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

            # 3. Naturlig Migrasjon (Flykt fra stress)
            # Hvis stresset er høyt, øker sjansen for å flytte på seg
            survivors = [n for n in z.population if n.alive]
            
            # Dynamisk migrasjonsrate: Høyere hvis det er trangt om plassen
            dynamic_rate = CONFIG['MIGRATION_RATE'] + (stress * 5.0)
            dynamic_rate = min(dynamic_rate, 0.5) # Max 50% flukt

            num_migrants = int(len(survivors) * dynamic_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    # Nå er det ingen tvang mot høyre. De vandrer tilfeldig.
                    # Men de som vandrer "feil" (tilbake til full sone) vil møte stress der også.
                    direction = random.choice([-1, 1])
                    
                    # Unntak: I Ursuppa (0) kan du bare gå oppover.
                    if z.id == 0: direction = 1
                    
                    new_id = z.id + direction
                    if 0 <= new_id < len(self.zones):
                        z.population.remove(m)
                        m.zone_id = new_id
                        m.energy -= 0.1 # Kostnad ved å flytte
                        self.zones[new_id].population.append(m)

        # 4. Evolusjon
        self.evolve_generation()
        self.gen += 1

    def evolve_generation(self):
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            
            if not survivors: continue
            
            # Reproduksjon basert på ledig kapasitet? 
            # Nei, i naturen får de barn uansett, så dør barna av sult.
            # Vi lager barn opp til en viss "biologisk maksgrense" (f.eks 400),
            # men Stress-funksjonen vil drepe dem i neste syklus.
            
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

# --- VERDENSMOTOR ---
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
    
    print(f"Starter GTRCM v4.0 EARTH SIMULATION...")

    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        x_data.append(w.gen)
        
        ax1.clear()
        for z in w.zones:
            if w.history_pop[z.id]:
                # HER VAR FEILEN - NÅ ER PARENTESEN PÅ PLASS:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        
        ax1.set_title(f"Gen {w.gen}: Økologisk Balanse")
        ax1.set_ylabel("Populasjon (Stress > 200)")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                lbl = f"{z.conf['name']} (Cost: {z.conf['base_cost']})"
                ax2.plot(x_data, w.history_coh[z.id], label=lbl, color=z.conf['color'], ls='--', lw=1)
        ax2.set_title("Evolusjonær Fitness (Koherens)")
        ax2.set_ylim(0, 1.1)
        ax2.legend(loc='lower right', fontsize='small')
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=10, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()