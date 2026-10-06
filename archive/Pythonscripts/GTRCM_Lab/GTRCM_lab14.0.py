import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import random
from dataclasses import dataclass

# --- GTRCM CONFIGURATION: v14.0 THE PHASE TRANSITION ---
# Filosofi: Termodynamisk kollaps + Strukturell Barriere (Hinne)

CONFIG = {
    'DIMENSIONS': 64,
    'CARRYING_CAPACITY': 350, 
    'RESOURCE_COLLAPSE_START': 400, # Her begynner maten i Ursuppa å forsvinne
    'COLLAPSE_RATE': 0.005,         # Hvor fort fordamper energien?
    'MIGRATION_RATE': 0.05,   
    'MUTATION_RATE': 0.1, 
    'STEPS_PER_FRAME': 30,     
    'INITIAL_ENERGY': 6.0,
    'BASE_METABOLISM': 0.05
}

# Soner: Definert ved Støy, Bias, og BARRIERE (Hinnen)
ZONES_SETUP = [
    # Sone 0: Ursuppa. Starter med masse energi, men null barriere.
    {'name': '1. Ursuppe', 'bias': 0.9, 'noise': 0.9, 'color': 'magenta', 'barrier': 0.0, 'density': 2.0},
    # Sone 1: Hav. Krever koherens > 0.4 for å komme inn.
    {'name': '2. Hav',     'bias': 0.6, 'noise': 0.6, 'color': 'blue',    'barrier': 0.4, 'density': 1.2},
    # Sone 2: Land. Krever koherens > 0.7.
    {'name': '3. Land',    'bias': 0.3, 'noise': 0.3, 'color': 'cyan',    'barrier': 0.7, 'density': 1.0},
    # Sone 3: Luft. Krever koherens > 0.85.
    {'name': '4. Luft',    'bias': 0.0, 'noise': 0.1, 'color': 'green',   'barrier': 0.85,'density': 0.9},
    # Sone 4: Mental. Krever koherens > 0.95. Ekstremt eksklusiv.
    {'name': '5. Mental',  'bias': -0.1,'noise': 0.02,'color': 'gold',    'barrier': 0.95,'density': 0.8} 
]

TROPHIC_LINKS = { 4: 1, 3: 2, 2: 1, 1:0 }

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float

class PhenotypeNode:
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age', 'last_coh']

    def __init__(self, genome, zone_id):
        self.genome = genome
        self.energy = CONFIG['INITIAL_ENERGY']
        self.alive = True
        self.zone_id = zone_id
        self.age = 0
        self.last_coh = 0.0

    def mutate(self):
        if random.random() < CONFIG['MUTATION_RATE']:
            noise = np.random.normal(0, 0.15, self.genome.weights.shape)
            mask = np.random.random(self.genome.weights.shape) < 0.2
            self.genome.weights[mask] += noise[mask]
            self.genome.bias += np.random.normal(0, 0.05)

    def process(self, input_signal, energy_density, prey_bonus):
        # 1. Respons (Koherens)
        val = np.tanh(np.dot(input_signal, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh
        
        # 2. Inntekt: Bestemt av sone-energi OG din evne til å fange den (coh)
        # Hvis energy_density går mot 0 (Ursuppe-kollaps), får du 0 uansett hvor smart du er.
        income = (energy_density * coh * 0.5) + (prey_bonus * coh)
        
        # 3. Kostnad
        total_cost = CONFIG['BASE_METABOLISM']
        
        self.energy += income - total_cost
        self.age += 1
        
        if self.energy <= 0: self.alive = False
        return coh

class World:
    def __init__(self):
        # Kopier setup for å kunne endre density underveis uten å ødelegge konstanten
        self.zones = [Zone(i, s.copy()) for i, s in enumerate(ZONES_SETUP)]
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        self.spawn_abiogenesis(50)

    def spawn_abiogenesis(self, count):
        for _ in range(count):
            g = Genome(np.random.uniform(-0.5,0.5,CONFIG['DIMENSIONS']), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0))

    def cycle(self):
        # --- RESSURS-KOLLAPS I URSUPPA ---
        # Fysikk: Maten tar slutt. Ingen magisk "kill switch", bare sult.
        if self.gen > CONFIG['RESOURCE_COLLAPSE_START']:
            # Reduser energitetthet lineært ned mot 0
            self.zones[0].conf['density'] = max(0.0, self.zones[0].conf['density'] - CONFIG['COLLAPSE_RATE'])

        # Vedlikehold av abiogenesis (kun hvis det er ressurser igjen)
        if self.zones[0].conf['density'] > 0.5 and len(self.zones[0].population) < 50:
             self.spawn_abiogenesis(5)

        biomass = {z.id: len(z.population) for z in self.zones}
        base_signal = np.random.uniform(-1, 1, CONFIG['DIMENSIONS'])
        
        for z in self.zones:
            reality = (base_signal * z.conf['noise']) + z.conf['bias']
            
            # Prey Logic
            prey_bonus = 0.0
            if z.id in TROPHIC_LINKS:
                prey_id = TROPHIC_LINKS[z.id]
                if biomass.get(prey_id, 0) > 20:
                    prey_bonus = 0.2

            avg_coh_sum = 0
            active = 0
            
            # --- PROCESS LOOP ---
            survivors = []
            for node in z.population:
                if node.alive:
                    node.mutate()
                    # Her er nøkkelen: income avhenger av z.conf['density']
                    c = node.process(reality, z.conf['density'], prey_bonus)
                    avg_coh_sum += c
                    active += 1
                    if node.alive: survivors.append(node)
            
            z.population = survivors
            if active > 0: z.avg_coh = avg_coh_sum / active
            else: z.avg_coh = 0

            # --- MIGRATION & THE MEMBRANE ---
            # Panikk: Hvis energitettheten faller (Ursuppa), vil alle vekk.
            mig_rate = CONFIG['MIGRATION_RATE']
            if z.conf['density'] < 0.5: mig_rate = 0.3 # Desperasjon

            for m in z.population:
                if random.random() < mig_rate:
                    direction = 1 if random.random() > 0.4 else -1
                    if z.id == 0: direction = 1 # Kun oppover fra suppa
                    
                    target_id = z.id + direction
                    if 0 <= target_id < len(self.zones):
                        target_z = self.zones[target_id]
                        
                        # --- HINNEN (THE MEMBRANE) ---
                        # Dette er fysikken som manglet i v13.
                        # Du kommer ikke inn i Havet uten orden.
                        if target_z.id > z.id: # Hvis du prøver å klatre opp
                            if m.last_coh < target_z.conf['barrier']:
                                # AVVIST AV HINNEN
                                m.energy -= 0.5 # Det koster å stange hodet i veggen
                                continue # Du blir værende i den døende sonen
                        
                        # Hvis du passerer hinnen:
                        z.population.remove(m)
                        m.zone_id = target_id
                        m.energy -= 1.0
                        target_z.population.append(m)

        self.reproduce()
        self.gen += 1

    def reproduce(self):
        for z in self.zones:
            # Reproduksjon krever energioverskudd
            candidates = [n for n in z.population if n.energy > 5.0]
            if not candidates: continue
            
            # Plassbegrensning
            if len(z.population) >= CONFIG['CARRYING_CAPACITY']: continue
            
            # Hvis energitettheten er 0 (Død Ursuppe), er reproduksjon fysisk umulig
            # (Ingen energi til å lage biomasse)
            if z.conf['density'] <= 0.05: continue 

            parent = random.choice(candidates)
            cg = Genome(parent.genome.weights.copy(), parent.genome.bias)
            child = PhenotypeNode(cg, z.id)
            parent.energy -= 2.5
            z.population.append(child)

    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_coh[z.id].append(z.avg_coh)

    def print_status(self):
        if self.gen % 50 == 0:
            status_line = f"Gen {self.gen:<5} | "
            for z in self.zones:
                symbol = "🟢" if len(z.population) > 10 else "💀"
                # Vis energitetthet for å se kollapsen i Sone 0
                status_line += f"{z.conf['name'][:3]}({z.conf['density']:.1f}):{len(z.population):<3} {symbol} | "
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
    
    print(f"Starter GTRCM v14.0: The Phase Transition...")
    print("Observer hvordan Ursuppa (Magenta) kollapser når density -> 0,")
    print("og hvordan 'Hinnen' hindrer zombier i å rømme til Havet.")
    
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
        
        # Vis kollaps-start
        ax1.axvline(x=CONFIG['RESOURCE_COLLAPSE_START'], color='red', linestyle='--', alpha=0.5, label="Ressurs-kollaps")
        
        ax1.set_title(f"Gen {w.gen}: Populasjon (Faseovergang)")
        ax1.set_ylabel("Biomasse")
        ax1.legend(loc='upper right', fontsize='small', ncol=2)
        ax1.grid(True, alpha=0.2)
        
        ax2.clear()
        for z in w.zones:
            if w.history_coh[z.id]:
                ax2.plot(x_data, w.history_coh[z.id], label=z.conf['name'], color=z.conf['color'], lw=1.5)

        ax2.set_title("Evolusjonær Kvalitet (Hinnen skiller smart fra dum)")
        ax2.set_ylabel("Koherens")
        ax2.set_ylim(0, 1.1)
        ax2.grid(True, alpha=0.2)

    ani = FuncAnimation(fig, update, interval=1, cache_frame_data=False)
    plt.show()

if __name__ == "__main__":
    run()