import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v12.2 THE GREAT FILTER ---
# Endringslogg:
# - TOXICITY: Skrudd opp kraftig. Ursuppa skal tømmes.
# - COMPLEXITY TAX: Sone 5 er nå dyr å bo i.
# - BLACK SWANS: Miljøskiftene er større, noe som dreper rigide (gamle) agenter.

CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 350, 
    'ABIOGENESIS_LIMIT': 500,  # Den røde linjen: Her starter utryddelsen av Sone 1
    'MIGRATION_RATE': 0.05,   
    'BASE_MUTATION_RATE': 0.1, 
    'STEPS_PER_FRAME': 30,     
    'INITIAL_ENERGY': 8.0,
    'RIGIDITY_FACTOR': 0.004,  # Hvor fort stivner systemet? (Aldring)
    'SEASON_LENGTH': 250,      # Hvor ofte kommer "The Black Swan"?
    'TOXICITY_INCREASE': 0.03  # Hvor fort blir suppa dødelig? (Opp fra 0.005)
}

# Soner
ZONES_SETUP = [
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.9, 'color': 'magenta', 'barrier': 0.0},
    {'name': '2. Hav',     'bias': 0.60, 'noise': 0.6, 'color': 'blue',    'barrier': 0.45},
    {'name': '3. Land',    'bias': 0.30, 'noise': 0.3, 'color': 'cyan',    'barrier': 0.75},
    {'name': '4. Luft',    'bias': 0.00, 'noise': 0.1, 'color': 'green',   'barrier': 0.85},
    {'name': '5. Mental',  'bias': -0.2, 'noise': 0.05,'color': 'gold',    'barrier': 0.96} # Høy barriere
]

TROPHIC_LINKS = { 4: 1, 3: 2, 2: 1, 1:0 }

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

class PhenotypeNode:
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age', 'last_coh', 'flexibility']

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0
        self.last_coh = 0.0
        self.flexibility = 1.0 

    def update_flexibility(self):
        # Jo eldre, jo stivere. Alpha-struktur låser seg.
        self.flexibility = np.exp(-self.age * CONFIG['RIGIDITY_FACTOR'])

    def mutate_structural(self):
        # Mutasjon er proporsjonal med fleksibilitet
        # Gamle, stive systemer klarer ikke endre vektene sine raskt nok når sjokket kommer
        effective_mutation = CONFIG['BASE_MUTATION_RATE'] * self.flexibility
        if random.random() < effective_mutation:
            noise = np.random.normal(0, 0.1 * self.flexibility, self.genome.weights.shape)
            mask = np.random.random(self.genome.weights.shape) < 0.2
            self.genome.weights[mask] += noise[mask]
            self.genome.bias += np.random.normal(0, 0.05 * self.flexibility)

    def process(self, noise_vec, zone_base_cost, stress, prey_bonus):
        # Koherens-beregning
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh 
        
        # Inntekt (Skill-based hunting: Må være smart for å spise)
        hunt_reward = prey_bonus * coh
        income = (coh * 0.35) + hunt_reward
        
        # Kostnad: Metamorfisk skatt + Soneskatt
        metamorphic_tax = 0.01 * self.flexibility 
        total_cost = zone_base_cost + stress + metamorphic_tax
        
        self.energy += income - total_cost
        self.age += 1
        self.update_flexibility()
        
        if self.energy <= 0: self.alive = False
        return coh

class World:
    def __init__(self):
        self.zones = [Zone(i, s) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        self.history_flex = [[] for _ in self.zones]
        self.soup_toxicity = 0.0
        self.spawn_abiogenesis(50)
        self.global_noise_shift = np.zeros(CONFIG['DIMENSIONS'])

    def spawn_abiogenesis(self, count):
        for _ in range(count):
            g = Genome(np.random.uniform(-0.5,0.5,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def update_environment(self):
        # SESONG-SJOKK (Black Swan)
        # Dette straffer "over-fitting". Gamle systemer som er perfekte for 
        # gårsdagens vektor vil kollapse når vektoren skifter retning.
        if self.gen % CONFIG['SEASON_LENGTH'] == 0 and self.gen > 0:
            shift_magnitude = 0.35 # Økt fra 0.15 (Hardere sjokk)
            self.global_noise_shift += np.random.normal(0, shift_magnitude, CONFIG['DIMENSIONS'])

    def cycle(self):
        self.update_environment()
        base_noise = np.random.uniform(-1, 1, CONFIG['DIMENSIONS']) + self.global_noise_shift
        
        # --- THE TOXIC CRADLE MECHANIC ---
        # Etter grensen, øk giften raskt.
        if self.gen > CONFIG['ABIOGENESIS_LIMIT']:
            self.soup_toxicity += CONFIG['TOXICITY_INCREASE']
        else:
            if len(self.zones[0].population) < 100: self.spawn_abiogenesis(10)
        
        biomass = {z.id: len(z.population) for z in self.zones}
        
        for z in self.zones:
            # --- ZONE COSTS ---
            # Grunnkostnad
            zone_cost = 0.02 + (z.id * 0.05)
            
            # Ursuppe-gift
            if z.id == 0: zone_cost += self.soup_toxicity
            
            # COMPLEXITY TAX: Sone 5 (Gull) er dyr å drifte
            if z.id == 4: zone_cost += 0.08 

            stress = max(0, (len(z.population) - CONFIG['CARRYING_CAPACITY']) * 0.01)

            prey_bonus = 0.0
            if z.id in TROPHIC_LINKS:
                prey_id = TROPHIC_LINKS[z.id]
                if biomass.get(prey_id, 0) > 30:
                    prey_bonus = 0.2

            reality = (base_noise * z.conf['noise']) + z.conf['bias']
            
            avg_coh_sum = 0
            avg_flex_sum = 0
            active = 0
            
            for node in z.population:
                if node.alive:
                    node.mutate_structural()
                    c = node.process(reality, zone_cost, stress, prey_bonus)
                    avg_coh_sum += c
                    avg_flex_sum += node.flexibility
                    active += 1
            
            if active > 0:
                z.avg_coh = avg_coh_sum / active
                z.avg_flex = avg_flex_sum / active
            else:
                z.avg_coh = 0; z.avg_flex = 0
            
            # --- MIGRATION (The Hinnen Effect) ---
            survivors = [n for n in z.population if n.alive]
            
            # Hvis suppa er giftig, prøv å rømme desperat (50% sjanse)
            base_mig_rate = CONFIG['MIGRATION_RATE']
            if z.id == 0 and self.soup_toxicity > 0.1: base_mig_rate = 0.5 

            for m in survivors:
                if random.random() < base_mig_rate:
                    direction = 1 if random.random() > 0.4 else -1
                    if z.id == 0: direction = 1 # Kun oppover fra suppa
                    
                    target_id = z.id + direction
                    if 0 <= target_id < len(self.zones):
                        target_zone = self.zones[target_id]
                        
                        if m.energy < 3.0: continue 
                        
                        # MEMBRANE CHECK: Hinnen slipper kun inn koherente systemer
                        if direction == 1:
                            if m.last_coh < target_zone.conf['barrier']:
                                m.energy -= 0.5 # Straff for avvisning
                                continue
                        
                        z.population.remove(m)
                        m.zone_id = target_id
                        m.energy -= 1.0 
                        target_zone.population.append(m)

        self.reproduce()
        self.gen += 1

    def reproduce(self):
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            
            if not survivors: continue
            
            target = CONFIG['CARRYING_CAPACITY']
            # Hvis suppa er giftig, stopp reproduksjon der (Hard limit)
            if z.id == 0 and self.soup_toxicity > 0.5: target = 0 
            
            curr = len(survivors)
            parents = survivors[:max(1, int(len(survivors)*0.4))]
            
            while curr < target:
                parent = random.choice(parents)
                if parent.energy < 5.0: break
                
                # Barnet starter med Flex = 1.0 (Metamorfisk fornyelse)
                cg = Genome(parent.genome.weights.copy(), parent.genome.bias)
                child = PhenotypeNode(cg, z.id)
                
                parent.energy -= 2.0
                z.population.append(child)
                curr += 1

    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_coh[z.id].append(z.avg_coh)
            self.history_flex[z.id].append(z.avg_flex)

    def print_status(self):
        if self.gen % 20 == 0:
            status_line = f"Gen {self.gen:<5} | "
            for z in self.zones:
                symbol = "🟢" 
                if len(z.population) < 10: symbol = "💀"
                elif z.avg_flex < 0.2: symbol = "🗿" # Statue (Rigid)
                status_line += f"{z.conf['name'][:3]}:{len(z.population):<3} {symbol} | "
            print(status_line)

class Zone:
    def __init__(self, id, setup):
        self.id = id
        self.conf = setup
        self.population = []
        self.avg_coh = 0
        self.avg_flex = 0

def run():
    w = World()
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    plt.subplots_adjust(hspace=0.3)
    
    print(f"Starter GTRCM v12.2: The Great Filter...")
    
    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        w.print_status()
        x_data.append(w.gen)
        
        # --- PLOT 1: BIOMASSE ---
        ax1.clear()
        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        
        ax1.axvline(x=CONFIG['ABIOGENESIS_LIMIT'], color='red', linestyle='--', alpha=0.5, label="Toxic Shift")
        # Tegn Black Swan events (Sjokk)
        for i in range(0, w.gen, CONFIG['SEASON_LENGTH']):
            ax1.axvline(x=i, color='black', linestyle=':', alpha=0.2)
            
        ax1.set_title(f"Gen {w.gen}: Den Endelige Filteringen")
        ax1.set_ylabel("Populasjon")
        ax1.legend(loc='upper right', fontsize='small', ncol=2)
        ax1.grid(True, alpha=0.2)
        
        # --- PLOT 2: KVALITET & RIGIDITET ---
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                # Solid = Koherens (Intelligens)
                ax2.plot(x_data, w.history_coh[z.id], color=z.conf['color'], ls='-', lw=1.5, alpha=0.9)
                # Stiplet = Fleksibilitet (Ungdom/Adaptivitet)
                if z.id > 1:
                    ax2.plot(x_data, w.history_flex[z.id], color=z.conf['color'], ls=':', lw=1.0, alpha=0.6)

        ax2.set_title("Evolusjonær Kvalitet (Hel linje) & Fleksibilitet (Stiplet)")
        ax2.set_ylabel("Score (0.0 - 1.0)")
        ax2.set_ylim(0, 1.1)
        ax2.grid(True, alpha=0.2)
        
        ax2.text(0.01, 0.05, "Prikket linje vertikalt = Black Swan Event", transform=ax2.transAxes, fontsize=8, bbox=dict(facecolor='white', alpha=0.7))

    ani = FuncAnimation(fig, update, interval=5, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()