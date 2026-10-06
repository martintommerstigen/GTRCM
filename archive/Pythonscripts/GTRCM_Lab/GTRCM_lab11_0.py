import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v11.0 THE HUNTER'S DILEMMA ---
# Endringslogg v11.0:
# - SKILL-BASED PREDATION: Jaktlykke skaleres nå med koherens.
#   Dumme dyr klarer ikke fange byttet, selv om havet er fullt.
#   Dette tetter det siste hullet som holdt zombiene i live.
CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 300, 
    'ABIOGENESIS_LIMIT': 400, 
    'MIGRATION_RATE': 0.03,   
    'MUTATION_RATE': 0.015,   
    'STEPS_PER_FRAME': 20,    
    'INITIAL_ENERGY': 6.0,
    'ENTROPY_RATE': 0.01      
}

ZONES_SETUP = [
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.8, 'color': 'magenta'},
    {'name': '2. Hav',     'bias': 0.70, 'noise': 0.5, 'color': 'blue'},
    {'name': '3. Fjæra',   'bias': 0.50, 'noise': 0.3, 'color': 'cyan'},
    {'name': '4. Land',    'bias': 0.30, 'noise': 0.1, 'color': 'green'},
    {'name': '5. Luft',    'bias': -0.15,'noise': 0.05,'color': 'grey'}
]

TROPHIC_LINKS = { 4: 1, 3: 2, 2: 1 }

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float
    origin_tier: int = 0 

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
        if zone_id > genome.origin_tier:
            genome.origin_tier = zone_id

    def process(self, noise_vec, zone_base_cost, population_stress, potential_prey_bonus):
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh 
        
        # --- THE HUNTER'S DILEMMA ---
        # Du får ikke hele bonusen gratis. Du må bruke hjernen for å fange maten.
        # En zombie (0.6) mister 40% av maten. En ørn (1.0) får alt.
        actual_hunt_reward = potential_prey_bonus * coh

        income = (coh * 0.4) + actual_hunt_reward
        
        # Entropi
        entropy_loss = self.energy * CONFIG['ENTROPY_RATE']
        total_cost = zone_base_cost + population_stress + entropy_loss
        
        self.energy += income - total_cost
        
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
        
        if self.gen > CONFIG['ABIOGENESIS_LIMIT']:
            self.soup_toxicity += 0.002
        if self.gen < CONFIG['ABIOGENESIS_LIMIT']:
            if len(self.zones[0].population) < 100:
                self.spawn_abiogenesis(10)
        
        biomass = {z.id: len(z.population) for z in self.zones}
        
        for z in self.zones:
            zone_cost = 0.02 + (z.id * 0.08)
            if z.id == 0: zone_cost = 0.01 + self.soup_toxicity

            current_pop = len(z.population)
            stress = 0.0
            if current_pop > CONFIG['CARRYING_CAPACITY']:
                ratio = current_pop / CONFIG['CARRYING_CAPACITY']
                stress = (ratio - 1.0) * 0.2
            
            # Beregn POTENSIELL bonus (hvor mye mat finnes?)
            potential_prey_bonus = 0.0
            if z.id in TROPHIC_LINKS:
                prey_zone_id = TROPHIC_LINKS[z.id]
                prey_count = biomass.get(prey_zone_id, 0)
                if prey_count > 50:
                    potential_prey_bonus = min(0.15, (prey_count / 1000.0)) 

            reality = (base_noise * z.conf['noise']) + z.conf['bias']
            avg_coh_sum = 0
            avg_bias_sum = 0
            avg_nrg_sum = 0
            active = 0
            
            for node in z.population:
                if node.alive:
                    metabolism_tax = 0.0
                    if node.genome.origin_tier > z.id:
                        metabolism_tax = 0.05 * (node.genome.origin_tier - z.id)
                    
                    # Send inn potential_prey_bonus, noden beregner selv hvor mye den fanger
                    c = node.process(reality, zone_cost + metabolism_tax, stress, potential_prey_bonus)
                    avg_coh_sum += c
                    avg_bias_sum += node.genome.bias
                    avg_nrg_sum += node.energy
                    active += 1
            
            if active > 0:
                z.avg_coh = avg_coh_sum / active
                z.avg_bias = avg_bias_sum / active
                z.avg_nrg = avg_nrg_sum / active
            else:
                z.avg_coh = 0; z.avg_bias = 0; z.avg_nrg = 0

            survivors = [n for n in z.population if n.alive]
            mig_rate = CONFIG['MIGRATION_RATE'] + (stress * 1.0)
            mig_rate = min(mig_rate, 0.4)
            if z.id == 0 and self.soup_toxicity > 0.05: mig_rate = 0.8 

            num_migrants = int(len(survivors) * mig_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    if m.energy < CONFIG['INITIAL_ENERGY'] * 0.5: continue
                    
                    choices = [-1, 1]
                    weights = [0.6, 0.4]
                    if z.id == 0: choices = [1]; weights = [1.0]
                    
                    direction = random.choices(choices, weights=weights)[0]
                    new_id = z.id + direction
                    
                    if new_id == 0: continue 

                    if direction == 1:
                        if m.last_coh < 0.6: continue 
                        difficulty = 0.1 + (z.id * 0.15)
                        if random.random() < difficulty: continue
                    
                    if direction == -1:
                        if m.last_coh < 0.7: continue 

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
                
                cg = Genome(parent.genome.weights.copy(), parent.genome.bias, parent.genome.origin_tier)
                cg.mutate()
                child = PhenotypeNode(cg, z.id)
                parent.energy -= 1.0 
                z.population.append(child)
                curr += 1

    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_coh[z.id].append(z.avg_coh)

    def print_status(self):
        print(f"\n--- GEN {self.gen} REPORT (Skill-based Hunting) ---")
        print(f"{'ZONE':<12} {'POP':<5} {'COH':<5} {'NRG':<8} {'BIAS':<6} {'STATUS'}")
        print("-" * 55)
        for z in self.zones:
            status = "🟢"
            if len(z.population) < 10: status = "💀"
            elif z.avg_coh > 0.9: status = "🦅" 
            elif z.avg_coh < 0.7: status = "🧟"
            
            print(f"{z.conf['name']:<12} {len(z.population):<5} {z.avg_coh:.2f}  {z.avg_nrg:<8.1f}  {z.avg_bias:+.2f}  {status}")

class Zone:
    def __init__(self, id, setup):
        self.id = id
        self.conf = setup
        self.population = []
        self.avg_coh = 0
        self.avg_bias = 0
        self.avg_nrg = 0

def run():
    w = World()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.3)
    
    print(f"Starter GTRCM v11.0: The Hunter's Dilemma...")
    
    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        w.print_status()
        x_data.append(w.gen)
        
        ax1.clear()
        ax1.axvline(x=CONFIG['ABIOGENESIS_LIMIT'], color='red', linestyle=':', alpha=0.5)

        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        
        ax1.set_title(f"Gen {w.gen}: Den Endelige Filteringen")
        ax1.set_ylabel("Biomasse")
        ax1.legend(loc='upper left', fontsize='small')
        ax1.grid(True, alpha=0.3)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                lbl = f"{z.conf['name']}"
                ax2.plot(x_data, w.history_coh[z.id], label=lbl, color=z.conf['color'], ls='--', lw=1)
        ax2.set_title("Evolusjonær Kvalitet (Jakt krever intelligens)")
        ax2.set_ylim(0, 1.1)
        ax2.legend(loc='lower right', fontsize='small')
        ax2.grid(True, alpha=0.3)

    ani = FuncAnimation(fig, update, interval=10, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()