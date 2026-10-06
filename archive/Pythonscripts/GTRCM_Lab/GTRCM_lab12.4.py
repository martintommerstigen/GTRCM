import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v13.0 THE THERMODYNAMIC FIELD ---
# Filosofi: Ingen hardkoding. Kun energi, entropi og strukturkostnad.

CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 300, 
    'ABIOGENESIS_LIMIT': 600,  # Etter dette slutter vi bare å gi "gratis liv". Resten er fysikk.
    'MIGRATION_RATE': 0.05,   
    'MUTATION_RATE': 0.1, 
    'STEPS_PER_FRAME': 20,     
    'INITIAL_ENERGY': 10.0,
    'ENTROPY_RATE': 0.0001,    # Hvor fort øker bakgrunnsstøyen i universet?
    'STRUCTURAL_COST': 0.005   # Hvor mye koster det å ha en kompleks hjerne? (Per vekt-enhet)
}

# Soner definert kun ved Signal/Støy og Energi-tetthet
# Sone 1: Mye energi, men ekstremt mye støy.
# Sone 5: Lite energi, lite støy (krever presisjon).
ZONES_SETUP = [
    {'name': '1. Ursuppe', 'bias': 1.0, 'noise': 1.0, 'energy_density': 1.5, 'color': 'magenta'},
    {'name': '2. Hav',     'bias': 0.7, 'noise': 0.7, 'energy_density': 1.2, 'color': 'blue'},
    {'name': '3. Land',    'bias': 0.4, 'noise': 0.4, 'energy_density': 1.0, 'color': 'cyan'},
    {'name': '4. Luft',    'bias': 0.1, 'noise': 0.2, 'energy_density': 0.9, 'color': 'green'},
    {'name': '5. Mental',  'bias': -0.1,'noise': 0.05,'energy_density': 0.8, 'color': 'gold'} 
]

# Trofiske nivåer (Energi flyter oppover)
TROPHIC_LINKS = { 4: 1, 3: 2, 2: 1, 1:0 }

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

class PhenotypeNode:
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age', 'last_coh', 'complexity']

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0
        self.last_coh = 0.0
        # Beregn kompleksitet (Alpha-struktur): Summen av absolutte vekter
        self.complexity = np.sum(np.abs(self.genome.weights))

    def mutate(self):
        # Enkel mutasjon. Ingen kunstig "aldring".
        # Fysikken straffer endring av komplekse systemer automatisk (destabilisering).
        if random.random() < CONFIG['MUTATION_RATE']:
            noise = np.random.normal(0, 0.1, self.genome.weights.shape)
            mask = np.random.random(self.genome.weights.shape) < 0.15
            self.genome.weights[mask] += noise[mask]
            self.genome.bias += np.random.normal(0, 0.05)
            # Oppdater kompleksitet etter mutasjon
            self.complexity = np.sum(np.abs(self.genome.weights))

    def process(self, input_signal, base_cost, prey_bonus):
        # 1. Respons (Koherens)
        # Signalet er allerede "forurenset" av global entropi før det treffer sansene
        val = np.tanh(np.dot(input_signal, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh
        
        # 2. Inntekt
        # Du får energi basert på hvor godt du "forstår" signalet (Koherens)
        # Pluss bonus hvis du er i et økosystem med mat (Prey)
        income = (coh * 0.4) + (prey_bonus * coh)
        
        # 3. KOSTNAD (Ren Termodynamikk)
        # Kostnad = Grunnleggende metabolisme + STRUKTURELL KOSTNAD
        # Det koster energi å opprettholde orden (høye vekter) mot entropi.
        structure_tax = self.complexity * CONFIG['STRUCTURAL_COST']
        
        total_cost = base_cost + structure_tax
        
        self.energy += income - total_cost
        self.age += 1
        
        if self.energy <= 0: self.alive = False
        return coh

class World:
    def __init__(self):
        self.zones = [Zone(i, s) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        self.global_entropy = 0.0
        self.spawn_abiogenesis(50)

    def spawn_abiogenesis(self, count):
        for _ in range(count):
            # Enkle genomer i starten (lave vekter = lav kostnad)
            g = Genome(np.random.uniform(-0.2,0.2,CONFIG['DIMENSIONS']), 0.0)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def cycle(self):
        # 1. Global Entropi øker over tid (Universet blir eldre og mer støyete)
        self.global_entropy += CONFIG['ENTROPY_RATE']
        
        # Abiogenesis stopper naturlig (ingen nye "gratis" agenter etter en stund)
        if self.gen < CONFIG['ABIOGENESIS_LIMIT']:
            if len(self.zones[0].population) < 50: self.spawn_abiogenesis(5)

        biomass = {z.id: len(z.population) for z in self.zones}
        
        # Generer globalt signal (Reality)
        base_signal = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        
        for z in self.zones:
            # Sone-spesifikk virkelighet
            # Jo høyere 'noise' i sonen, jo mer kaotisk er signalet.
            # Global Entropi legges til som ekstra støy på toppen.
            zone_noise_level = z.conf['noise'] + self.global_entropy
            reality = (base_signal * zone_noise_level) + z.conf['bias']
            
            # Energitetthet: Ursuppa har mye energi, Mental sone har lite.
            # Men Ursuppa har også enormt mye støy nå (pga entropi).
            base_metabolism = 0.05 # Fast "livskostnad"
            
            # Prey Bonus (Økologisk kobling)
            prey_bonus = 0.0
            if z.id in TROPHIC_LINKS:
                prey_id = TROPHIC_LINKS[z.id]
                if biomass.get(prey_id, 0) > 20:
                    prey_bonus = 0.2 * z.conf['energy_density']

            avg_coh_sum = 0
            active = 0
            
            survivors = []
            for node in z.population:
                if node.alive:
                    node.mutate()
                    # Kjernen i fysikken: Klarer strukturen (Complexity) å løse signalet (Reality)
                    # billig nok til å dekke kostnaden (Structure Tax)?
                    c = node.process(reality, base_metabolism, prey_bonus)
                    
                    avg_coh_sum += c
                    active += 1
                    if node.alive: survivors.append(node)
            
            z.population = survivors
            if active > 0: z.avg_coh = avg_coh_sum / active
            else: z.avg_coh = 0

            # --- NATURLIG MIGRASJON (Diffusjon) ---
            # Ingen tvang. Agenter flytter seg hvis de har overskuddsenergi og søker nye nisjer.
            # Eller hvis de sulter (desperasjon).
            
            for m in z.population:
                # Sannsynlighet for migrasjon øker hvis det er trangt (Carrying Capacity)
                crowding = len(z.population) / CONFIG['CARRYING_CAPACITY']
                mig_prob = CONFIG['MIGRATION_RATE'] * crowding
                
                if random.random() < mig_prob:
                    direction = 1 if random.random() > 0.4 else -1 # Tendens oppover
                    target_id = z.id + direction
                    
                    if 0 <= target_id < len(self.zones):
                        target_z = self.zones[target_id]
                        
                        # Barriere-sjekk (Physics):
                        # Du kan ikke overleve i Sone 5 hvis du er en kaotisk Sone 1 organisme.
                        # Ikke fordi det er en "vegg", men fordi du sulter ihjel der med en gang.
                        # Vi lar dem prøve. Fysikken dreper dem hvis de feiler.
                        
                        z.population.remove(m)
                        m.zone_id = target_id
                        m.energy -= 1.5 # Energikostnad ved å flytte seg
                        target_z.population.append(m)

        self.reproduce()
        self.gen += 1

    def reproduce(self):
        for z in self.zones:
            # Naturlig utvalg: Kun de med energi kan reprodusere
            # Sortering er ikke nødvendig for fysikken, men effektiviserer koden.
            candidates = [n for n in z.population if n.energy > 6.0]
            
            if not candidates: continue
            
            # Logistisk vekstbegrensning (Plassmangel)
            if len(z.population) >= CONFIG['CARRYING_CAPACITY']: continue
            
            # Reproduksjon
            parent = random.choice(candidates)
            cg = Genome(parent.genome.weights.copy(), parent.genome.bias)
            child = PhenotypeNode(cg, z.id)
            parent.energy -= 3.0 # Fødsel er dyrt
            z.population.append(child)

    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_coh[z.id].append(z.avg_coh)

    def print_status(self):
        if self.gen % 50 == 0:
            status_line = f"Gen {self.gen:<5} (Entropy: {self.global_entropy:.3f}) | "
            for z in self.zones:
                symbol = "🟢" if len(z.population) > 10 else "💀"
                status_line += f"{z.conf['name'][:3]}:{len(z.population):<3} {symbol} | "
            print(status_line)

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
    
    print(f"Starter GTRCM v13.0: The Thermodynamic Field...")
    print("Ingen hardkoding. Ingen kunstig død. Kun energi og entropi.")
    
    x_data = []

    def update(frame):
        for _ in range(CONFIG['STEPS_PER_FRAME']):
            w.cycle()
        w.log_data()
        w.print_status()
        x_data.append(w.gen)
        
        ax1.clear()
        for z in w.zones:
            if w.history_pop[z.id]:
                ax1.plot(x_data, w.history_pop[z.id], label=z.conf['name'], color=z.conf['color'], lw=2)
        
        # Vis hvor abiogenesis stopper (ikke død, men stopp i tilførsel)
        ax1.axvline(x=CONFIG['ABIOGENESIS_LIMIT'], color='gray', linestyle=':', alpha=0.5)
        
        ax1.set_title(f"Gen {w.gen}: Populasjonsdynamikk (Entropidrevet)")
        ax1.set_ylabel("Populasjon")
        ax1.legend(loc='upper right', fontsize='small', ncol=2)
        ax1.grid(True, alpha=0.2)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                ax2.plot(x_data, w.history_coh[z.id], label=z.conf['name'], color=z.conf['color'], lw=1.5)

        ax2.set_title("Evolusjonær Koherens (Uten kunstig skatt)")
        ax2.set_ylabel("Koherens")
        ax2.set_ylim(0, 1.1)
        ax2.grid(True, alpha=0.2)

    ani = FuncAnimation(fig, update, interval=1, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()