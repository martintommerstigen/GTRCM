import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION (SPEED OPTIMIZED) ---
CONFIG = {
    'DIMENSIONS': 64,
    'ZONE_CAPACITY': 200,     # Plass per sone
    'MIGRATION_RATE': 0.20,   # 20% sjanse for å flytte når det er fullt
    'MUTATION_RATE': 0.05,    # Høyere mutasjon for raskere tilpasning
    'STEPS_PER_FRAME': 10,    # Kjører 50 generasjoner per bildeoppdatering (TURBO)
    'INITIAL_ENERGY': 5.0
}

# --- 5-TRINNS EVOLUSJONSSTIGE ---
ZONES_SETUP = [
    {'name': '1. Ursuppe', 'bias': 0.8,  'noise': 0.8, 'color': 'magenta'}, # Gratis energi
    {'name': '2. Hav',     'bias': 0.6,  'noise': 0.6, 'color': 'blue'},    # Stabilt
    {'name': '3. Strand',  'bias': 0.3,  'noise': 0.7, 'color': 'cyan'},    # Kaotisk filter
    {'name': '4. Land',    'bias': 0.1,  'noise': 0.6, 'color': 'green'},   # Tungt arbeid
    {'name': '5. Luft',    'bias': -0.2, 'noise': 0.4, 'color': 'grey'}     # Ultimat mestring
]

# --- KJERNELOGIKK ---
@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

    def mutate(self):
        # Rask vektorisert mutasjon
        if random.random() < CONFIG['MUTATION_RATE']:
            noise = np.random.normal(0, 0.2, self.weights.shape)
            mask = np.random.random(self.weights.shape) < 0.1
            self.weights[mask] += noise[mask]
            self.bias += np.random.normal(0, 0.05)

class PhenotypeNode:
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age'] # Minne-optimalisering

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0

    def process(self, noise_vec, cost):
        # Kjernen i GTRCM: Projeksjon
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.energy += (coh * 0.3) - cost # 0.3 er reward factor
        if self.energy <= 0: self.alive = False
        return coh

# --- VERDENSMOTOR ---
class Zone:
    def __init__(self, id, setup):
        self.id = id
        self.conf = setup
        self.population = []
        self.avg_coh = 0

class World:
    def __init__(self):
        self.zones = [Zone(i, s) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        
        # Big Bang i Ursuppa
        for _ in range(50):
            g = Genome(np.random.uniform(-1,1,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def cycle(self):
        # 1. Prosesser Liv
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        
        for z in self.zones:
            # Lokal virkelighet
            reality = (base_noise * z.conf['noise']) + z.conf['bias']
            cost = 0.05 + (z.id * 0.03) # Det blir dyrere lenger opp i systemet
            
            total_coh = 0
            active_count = 0
            
            for node in z.population:
                if node.alive:
                    total_coh += node.process(reality, cost)
                    active_count += 1
            
            z.avg_coh = (total_coh / active_count) if active_count > 0 else 0

        # 2. Migrasjon (Diffusjon) - OPPDATERT LOGIKK
        for z in self.zones:
            alive = [n for n in z.population if n.alive]
            
            # ENDRING: Vi starter migrasjon allerede når det er 80% fullt!
            # Dette garanterer en jevn strøm av eventyrere.
            threshold = CONFIG['ZONE_CAPACITY'] * 0.8 
            
            if len(alive) >= threshold:
                # La 10% av befolkningen prøve å reise hver syklus
                num_migrants = int(len(alive) * 0.1) 
                
                # Sikre at vi har nok folk å sende
                if num_migrants > 0:
                    migrants = random.sample(alive, num_migrants)
                    
                    for m in migrants:
                        # Ursuppa (0) pumper ALLTID utover (til høyre)
                        direction = 1 if z.id == 0 else random.choice([-1, 1])
                        new_id = z.id + direction
                        
                        if 0 <= new_id < len(self.zones):
                            # Sjekk om nabo-sonen har plass før vi drar? 
                            # Nei, i GTRCM presser vi oss inn! (Invasjon)
                            z.population.remove(m)
                            m.zone_id = new_id
                            m.energy -= 0.1 # Lav reisekostnad
                            self.zones[new_id].population.append(m)
        # 3. Evolusjon (Fødsler og Død)
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            
            # Tøm sonen for døde kropper
            z.population = survivors 
            
            if not survivors: continue
            
            # Fyll opp hvis det er plass
            fill_limit = min(CONFIG['ZONE_CAPACITY'], len(survivors)*3)
            curr_pop = len(survivors)
            
            while curr_pop < fill_limit:
                parent = random.choice(survivors[:max(1, len(survivors)//3)]) # Velg fra topp 33%
                # Kloning med mutasjon
                child_w = parent.genome.weights.copy()
                child_b = parent.genome.bias
                child_g = Genome(child_w, child_b)
                child_g.mutate()
                z.population.append(PhenotypeNode(child_g, z.id))
                curr_pop += 1
        
        self.gen += 1

    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_coh[z.id].append(z.avg_coh)

# --- DASHBORD ---
def run():
    w = World()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.3)
    
    print(f"Starter GTRCM v3.1 SPEED... Kjører {CONFIG['STEPS_PER_FRAME']} generasjoner per frame.")

    x_data = []

    def update(frame):
        # TURBO-LOOP: Kjører logikken mange ganger uten å tegne
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        x_data.append(w.gen)
        
        # Tegn Populasjon
        ax1.clear()
        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        ax1.set_title(f"Gen {w.gen}: Kolonisering av Sonene")
        ax1.set_ylabel("Populasjon")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        # Tegn Intelligens
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                ax2.plot(x_data, w.history_coh[z.id], color=z.conf['color'], ls='--', lw=1)
        ax2.set_title("Tilpasning (Koherens)")
        ax2.set_ylim(0, 1.1)
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=10, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()