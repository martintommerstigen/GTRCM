import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v10.0 THE GAIA COMPLEX ---
# Endringslogg v10.0:
# - TROFISKE KOBLINGER: Energi flyter fra lave lag til høye lag.
#   Luft spiser av Havet. Land spiser av Fjæra.
# - SEKUNDÆR MIGRASJON: Det er lov å flytte nedover!
#   Dette tillater "Hval-strategier" (Høy hjerne i enkelt miljø).
# - GLOBAL INTERDEPENDENCE: Sonene er ikke lenger isolerte øyer.
CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 300, # Økt litt for å tåle predasjon
    'ABIOGENESIS_LIMIT': 400, 
    'MIGRATION_RATE': 0.03,   # Økt flyt
    'MUTATION_RATE': 0.015,   
    'STEPS_PER_FRAME': 10,    
    'INITIAL_ENERGY': 6.0     
}

ZONES_SETUP = [
    {'name': '1. Ursuppe', 'bias': 0.90, 'noise': 0.8, 'color': 'magenta'}, # Giftig
    {'name': '2. Hav',     'bias': 0.70, 'noise': 0.5, 'color': 'blue'},    # Produsent
    {'name': '3. Fjæra',   'bias': 0.50, 'noise': 0.3, 'color': 'cyan'},    # Mellomledd
    {'name': '4. Land',    'bias': 0.30, 'noise': 0.1, 'color': 'green'},   # Konsument
    {'name': '5. Luft',    'bias': -0.15,'noise': 0.05,'color': 'grey'}     # Apex (Spiser av Hav)
]

# Definerer hvem som spiser av hvem (Zone ID -> Target Zone ID)
# Luft (4) jakter i Havet (1). Land (3) jakter i Fjæra (2).
TROPHIC_LINKS = {
    4: 1, # Luft -> Hav (Sjøfugl)
    3: 2, # Land -> Fjæra (Bjørn/Oter)
    2: 1  # Fjæra -> Hav
}

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float
    # Vi legger til 'origin_tier' for å spore om en hval kommer fra land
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
        # Oppdater origin hvis vi blir født i en høyere sone
        if zone_id > genome.origin_tier:
            genome.origin_tier = zone_id

    def process(self, noise_vec, zone_base_cost, population_stress, prey_abundance_bonus):
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh 
        
        # Inntekt består nå av: Egen produksjon + Jakt (Prey Bonus)
        income = (coh * 0.4) + prey_abundance_bonus
        
        total_cost = zone_base_cost + population_stress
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
        
        # Miljø-dynamikk
        if self.gen > CONFIG['ABIOGENESIS_LIMIT']:
            self.soup_toxicity += 0.002
        if self.gen < CONFIG['ABIOGENESIS_LIMIT']:
            if len(self.zones[0].population) < 100:
                self.spawn_abiogenesis(10)
        
        # 1. BEREGN BIOMASSE FOR HVER SONE (For predasjon)
        biomass = {z.id: len(z.population) for z in self.zones}
        
        for z in self.zones:
            # Kostnad (Thermodynamic Ladder)
            zone_cost = 0.02 + (z.id * 0.08)
            if z.id == 0: zone_cost = 0.01 + self.soup_toxicity

            # Stress
            current_pop = len(z.population)
            stress = 0.0
            if current_pop > CONFIG['CARRYING_CAPACITY']:
                ratio = current_pop / CONFIG['CARRYING_CAPACITY']
                stress = (ratio - 1.0) * 0.2
            
            # --- PREDASTION / MATKJEDE ---
            # Sjekk om denne sonen spiser av en annen
            prey_bonus = 0.0
            if z.id in TROPHIC_LINKS:
                prey_zone_id = TROPHIC_LINKS[z.id]
                prey_count = biomass.get(prey_zone_id, 0)
                # Hvis det er mye mat (over 50 individer), få bonus
                if prey_count > 50:
                    # Bonus er liten men viktig. Avhengig av byttedyr-mengde.
                    prey_bonus = min(0.15, (prey_count / 1000.0)) 

            # Prosesser Liv
            reality = (base_noise * z.conf['noise']) + z.conf['bias']
            avg_coh_sum = 0
            active = 0
            
            for node in z.population:
                if node.alive:
                    # En "Hval" (High Origin Tier i Low Zone) betaler en ekstra "Metabolism Tax"
                    # men nyter godt av lav støy.
                    metabolism_tax = 0.0
                    if node.genome.origin_tier > z.id:
                        metabolism_tax = 0.05 * (node.genome.origin_tier - z.id)
                    
                    c = node.process(reality, zone_cost + metabolism_tax, stress, prey_bonus)
                    avg_coh_sum += c
                    active += 1
            z.avg_coh = (avg_coh_sum / active) if active > 0 else 0

            # --- MIGRASJON (NÅ TO-VEIS!) ---
            survivors = [n for n in z.population if n.alive]
            mig_rate = CONFIG['MIGRATION_RATE'] + (stress * 1.0)
            mig_rate = min(mig_rate, 0.4) # Høyere rate, mer flyt
            
            if z.id == 0 and self.soup_toxicity > 0.05: mig_rate = 0.8 

            num_migrants = int(len(survivors) * mig_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    if m.energy < CONFIG['INITIAL_ENERGY'] * 0.5: continue
                    
                    # Retning: Nedover (-1) er nå lov og lettere!
                    choices = [-1, 1]
                    weights = [0.6, 0.4] # Lettere å falle ned enn å klatre opp
                    if z.id == 0: 
                        choices = [1]
                        weights = [1.0]
                    
                    direction = random.choices(choices, weights=weights)[0]
                    new_id = z.id + direction
                    
                    # ONE-WAY VALVE TIL URSUPPA
                    if new_id == 0: continue 

                    # Tyngdekraft (Oppover er fortsatt tungt)
                    if direction == 1:
                        if m.last_coh < 0.6: continue # Må være smart for å klatre
                        difficulty = 0.1 + (z.id * 0.15)
                        if random.random() < difficulty: continue
                    
                    # Nedover (Hval-migrasjon)
                    # Krever at du er smart nok til å ikke bare være "søppel" som faller
                    if direction == -1:
                        if m.last_coh < 0.7: continue # Kun smarte får "invadere" nedover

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
    
    print(f"Starter GTRCM v10.0: The Gaia Complex...")
    print(f"Observer koblingen mellom Blå (Hav) og Grå (Luft).")
    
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
        
        ax1.set_title(f"Gen {w.gen}: Trofiske Koblinger & Hval-migrasjon")
        ax1.set_ylabel("Biomasse")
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