import numpy as np
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import tkinter as tk
from tkinter import ttk
import random
from dataclasses import dataclass

# --- GTRCM CORE LOGIC (Uendret kjerne, men tilpasset GUI) ---

@dataclass
class Genome:
    weights: np.ndarray 
    bias: float
    origin_tier: int = 0 

    def mutate(self, rate):
        if random.random() < rate:
            noise = np.random.normal(0, 0.15, self.weights.shape)
            mask = np.random.random(self.weights.shape) < 0.15
            self.weights[mask] += noise[mask]
            self.bias += np.random.normal(0, 0.05)

class PhenotypeNode:
    __slots__ = ['genome', 'energy', 'alive', 'zone_id', 'age', 'last_coh']
    def __init__(self, genome, zone_id, initial_energy):
        self.genome = genome
        self.energy = initial_energy
        self.alive = True
        self.zone_id = zone_id
        self.age = 0
        self.last_coh = 0.0
        if zone_id > genome.origin_tier:
            genome.origin_tier = zone_id

    def process(self, noise_vec, zone_base_cost, population_stress, potential_prey_bonus, entropy_rate):
        val = np.tanh(np.dot(noise_vec, self.genome.weights) + self.genome.bias)
        coh = abs(val)
        self.last_coh = coh 
        
        # Skill-based hunting (Hunter's Dilemma)
        actual_hunt_reward = potential_prey_bonus * coh
        income = (coh * 0.4) + actual_hunt_reward
        
        entropy_loss = self.energy * entropy_rate
        total_cost = zone_base_cost + population_stress + entropy_loss
        
        self.energy += income - total_cost
        if self.energy <= 0: self.alive = False
        return coh

class Zone:
    def __init__(self, id, name, color, noise, bias):
        self.id = id
        self.name = name
        self.color = color
        self.noise = noise
        self.bias = bias
        self.population = []
        self.avg_coh = 0
        self.avg_nrg = 0

class World:
    def __init__(self):
        self.zones = [
            Zone(0, '1. Ursuppe', 'magenta', 0.8, 0.90),
            Zone(1, '2. Hav',     'blue',    0.5, 0.70),
            Zone(2, '3. Fjæra',   'cyan',    0.3, 0.50),
            Zone(3, '4. Land',    'green',   0.1, 0.30),
            Zone(4, '5. Luft',    'grey',    0.05,-0.15)
        ]
        self.trophic_links = { 4: 1, 3: 2, 2: 1 }
        self.gen = 0
        self.history_pop = [[] for _ in self.zones]
        self.history_coh = [[] for _ in self.zones]
        self.soup_toxicity = 0.0
        
        # Default Params (vil bli overstyrt av GUI)
        self.carrying_cap = 300
        self.mutation_rate = 0.015
        self.migration_rate = 0.03
        self.entropy_rate = 0.01
        self.initial_energy = 6.0
        self.abiogenesis_limit = 400
        self.ladder_steepness = 0.08 # Hvor mye dyrere neste nivå er

        # Start life
        self.spawn_abiogenesis(50)

    def spawn_abiogenesis(self, count):
        for _ in range(count):
            g = Genome(np.random.uniform(-0.5,0.5,64), 0.1)
            self.zones[0].population.append(PhenotypeNode(g, 0, self.initial_energy))

    def cycle(self):
        base_noise = np.random.uniform(-1, 1, 64)
        
        # Miljødynamikk
        if self.gen > self.abiogenesis_limit: self.soup_toxicity += 0.002
        if self.gen < self.abiogenesis_limit and len(self.zones[0].population) < 100:
            self.spawn_abiogenesis(10)

        biomass = {z.id: len(z.population) for z in self.zones}

        for z in self.zones:
            # Kostnadskalkyle
            zone_cost = 0.02 + (z.id * self.ladder_steepness)
            if z.id == 0: zone_cost = 0.01 + self.soup_toxicity

            current_pop = len(z.population)
            stress = 0.0
            if current_pop > self.carrying_cap:
                ratio = current_pop / self.carrying_cap
                stress = (ratio - 1.0) * 0.2
            
            # Predasjon
            potential_prey_bonus = 0.0
            if z.id in self.trophic_links:
                prey_id = self.trophic_links[z.id]
                if biomass.get(prey_id, 0) > 50:
                    potential_prey_bonus = min(0.15, (biomass.get(prey_id,0)/1000.0))

            # Prosesser noder
            reality = (base_noise * z.noise) + z.bias
            avg_coh, avg_nrg, active = 0, 0, 0
            
            for node in z.population:
                if node.alive:
                    metabolism_tax = 0.0
                    if node.genome.origin_tier > z.id:
                        metabolism_tax = 0.05 * (node.genome.origin_tier - z.id)
                    
                    c = node.process(reality, zone_cost + metabolism_tax, stress, potential_prey_bonus, self.entropy_rate)
                    avg_coh += c
                    avg_nrg += node.energy
                    active += 1
            
            z.avg_coh = (avg_coh / active) if active > 0 else 0
            z.avg_nrg = (avg_nrg / active) if active > 0 else 0

            # Migrasjon
            survivors = [n for n in z.population if n.alive]
            mig_rate = self.migration_rate + (stress * 1.0)
            mig_rate = min(mig_rate, 0.4)
            if z.id == 0 and self.soup_toxicity > 0.05: mig_rate = 0.8

            num_migrants = int(len(survivors) * mig_rate)
            if num_migrants > 0:
                migrants = random.sample(survivors, num_migrants)
                for m in migrants:
                    if m.energy < self.initial_energy * 0.5: continue
                    
                    direction = random.choices([-1, 1], weights=[0.6, 0.4])[0]
                    if z.id == 0: direction = 1
                    
                    new_id = z.id + direction
                    if new_id == 0: continue # Valve check

                    # Filters
                    if direction == 1: # Opp
                        if m.last_coh < 0.6: continue
                        if random.random() < (0.1 + (z.id * 0.15)): continue
                    if direction == -1: # Ned
                        if m.last_coh < 0.7: continue
                    
                    if 0 <= new_id < len(self.zones):
                        z.population.remove(m)
                        m.zone_id = new_id
                        m.energy -= 1.5
                        self.zones[new_id].population.append(m)

        # Reproduksjon
        for z in self.zones:
            survivors = [n for n in z.population if n.alive]
            survivors.sort(key=lambda x: x.energy, reverse=True)
            z.population = survivors
            if not survivors: continue
            
            target = self.carrying_cap
            curr = len(survivors)
            parents = survivors[:max(1, len(survivors)//2)]
            
            while curr < target:
                parent = random.choice(parents)
                req_energy = 4.0 + (z.id * 0.5)
                if parent.energy < req_energy: break
                
                cg = Genome(parent.genome.weights.copy(), parent.genome.bias, parent.genome.origin_tier)
                cg.mutate(self.mutation_rate)
                child = PhenotypeNode(cg, z.id, self.initial_energy)
                parent.energy -= 1.0
                z.population.append(child)
                curr += 1
        
        self.gen += 1
        
    def log_data(self):
        for z in self.zones:
            self.history_pop[z.id].append(len(z.population))
            self.history_coh[z.id].append(z.avg_coh)

# --- GUI APPLICATION ---

class GTRCM_App:
    def __init__(self, root):
        self.root = root
        self.root.title("GTRCM Simulator v1.0 - The Reality Engine")
        self.root.geometry("1400x900")
        
        # --- THE WORLD ---
        self.world = World()
        self.is_running = False

        # --- LAYOUT ---
        # Left Panel: Controls
        self.left_frame = ttk.Frame(root, padding="10")
        self.left_frame.pack(side=tk.LEFT, fill=tk.Y)
        
        # Right Panel: Graphs
        self.right_frame = ttk.Frame(root)
        self.right_frame.pack(side=tk.RIGHT, fill=tk.BOTH, expand=True)

        # --- CONTROLS ---
        ttk.Label(self.left_frame, text="SIMULATION CONTROLS", font=("Arial", 14, "bold")).pack(pady=10)
        
        self.btn_start = ttk.Button(self.left_frame, text="START / PAUSE", command=self.toggle_sim)
        self.btn_start.pack(fill=tk.X, pady=5)
        
        self.btn_reset = ttk.Button(self.left_frame, text="RESET WORLD", command=self.reset_sim)
        self.btn_reset.pack(fill=tk.X, pady=5)

        ttk.Separator(self.left_frame, orient='horizontal').pack(fill='x', pady=10)

        # PRESETS
        ttk.Label(self.left_frame, text="Load Model (Preset):", font=("Arial", 10, "bold")).pack(anchor="w")
        self.preset_var = tk.StringVar()
        self.preset_combo = ttk.Combobox(self.left_frame, textvariable=self.preset_var)
        self.preset_combo['values'] = ("Hunter's Dilemma (Balanced)", "Zombie Economy (Low Entropy)", "Ursuppe Death (High Tox)", "Free Lunch (Zero Cost)")
        self.preset_combo.current(0)
        self.preset_combo.pack(fill=tk.X, pady=5)
        self.preset_combo.bind("<<ComboboxSelected>>", self.apply_preset)

        ttk.Separator(self.left_frame, orient='horizontal').pack(fill='x', pady=10)

        # SLIDERS
        self.sliders = {}
        self.create_slider("Entropy Rate (%)", 0.0, 0.05, 0.01, "entropy_rate")
        self.create_slider("Ladder Steepness", 0.0, 0.20, 0.08, "ladder_steepness")
        self.create_slider("Mutation Rate", 0.0, 0.10, 0.015, "mutation_rate")
        self.create_slider("Carrying Capacity", 100, 1000, 300, "carrying_cap")

        ttk.Separator(self.left_frame, orient='horizontal').pack(fill='x', pady=10)

        # LIVE STATS
        ttk.Label(self.left_frame, text="LIVE TELEMETRY", font=("Arial", 12, "bold")).pack(pady=5)
        self.stat_labels = {}
        for z in self.world.zones:
            frame = ttk.Frame(self.left_frame)
            frame.pack(fill=tk.X, pady=2)
            lbl = ttk.Label(frame, text=f"{z.name}: ...", font=("Consolas", 9))
            lbl.pack(anchor="w")
            self.stat_labels[z.id] = lbl

        # --- GRAPHS ---
        self.fig, (self.ax1, self.ax2) = plt.subplots(2, 1, figsize=(8, 8))
        self.fig.subplots_adjust(hspace=0.3)
        self.canvas = FigureCanvasTkAgg(self.fig, master=self.right_frame)
        self.canvas.get_tk_widget().pack(fill=tk.BOTH, expand=True)

        # Start loop
        self.update_loop()

    def create_slider(self, label, min_val, max_val, init_val, attr_name):
        frame = ttk.Frame(self.left_frame)
        frame.pack(fill=tk.X, pady=5)
        ttk.Label(frame, text=label).pack(anchor="w")
        
        # Scaling trick: sliders use integers, we convert to float
        is_float = isinstance(init_val, float)
        scale_factor = 1000 if is_float else 1
        
        var = tk.DoubleVar(value=init_val * scale_factor)
        scale = ttk.Scale(frame, from_=min_val*scale_factor, to=max_val*scale_factor, variable=var, orient=tk.HORIZONTAL)
        scale.pack(fill=tk.X)
        
        # Store ref to update world later
        self.sliders[attr_name] = (var, scale_factor)

    def apply_preset(self, event=None):
        choice = self.preset_var.get()
        # Defaults
        s = self.sliders
        
        if choice == "Hunter's Dilemma (Balanced)":
            s['entropy_rate'][0].set(0.01 * 1000)
            s['ladder_steepness'][0].set(0.08 * 1000)
            s['mutation_rate'][0].set(0.015 * 1000)
            s['carrying_cap'][0].set(300)
            
        elif choice == "Zombie Economy (Low Entropy)":
            s['entropy_rate'][0].set(0.001 * 1000) # Nesten gratis å leve
            s['ladder_steepness'][0].set(0.02 * 1000) # Billig å klatre
            
        elif choice == "Ursuppe Death (High Tox)":
            self.world.soup_toxicity = 0.5 # Instant death zone
            
        elif choice == "Free Lunch (Zero Cost)":
            s['entropy_rate'][0].set(0.0)
            s['ladder_steepness'][0].set(0.0)

    def update_world_params(self):
        # Hent verdier fra slidere og dytt inn i verden
        for attr, (var, factor) in self.sliders.items():
            val = var.get() / factor
            setattr(self.world, attr, val)

    def toggle_sim(self):
        self.is_running = not self.is_running

    def reset_sim(self):
        self.is_running = False
        self.world = World()
        self.apply_preset() # Re-apply current preset
        self.ax1.clear()
        self.ax2.clear()
        self.canvas.draw()

    def update_loop(self):
        if self.is_running:
            self.update_world_params()
            # Kjør X steg per frame for hastighet
            steps = 10
            for _ in range(steps):
                self.world.cycle()
            
            self.world.log_data()
            self.draw_graphs()
            self.update_stats()
            
        self.root.after(50, self.update_loop)

    def update_stats(self):
        for z in self.world.zones:
            txt = f"{z.name:<10} | Pop: {len(z.population):<4} | IQ: {z.avg_coh:.2f} | NRG: {z.avg_nrg:.1f}"
            if len(z.population) > 10 and z.avg_coh > 0.9: txt += " 🦅"
            elif len(z.population) > 10 and z.avg_coh < 0.6: txt += " 🧟"
            elif len(z.population) < 5: txt += " 💀"
            self.stat_labels[z.id].config(text=txt)

    def draw_graphs(self):
        x_data = range(len(self.world.history_pop[0]))
        
        self.ax1.clear()
        self.ax1.axvline(x=self.world.abiogenesis_limit, color='red', linestyle=':', alpha=0.5)
        for z in self.world.zones:
            if self.world.history_pop[z.id]:
                self.ax1.plot(x_data, self.world.history_pop[z.id], label=z.name, color=z.color, lw=2)
        self.ax1.set_ylabel("Populasjon")
        self.ax1.legend(loc='upper left', fontsize='x-small')
        self.ax1.grid(True, alpha=0.3)
        self.ax1.set_title(f"Gen {self.world.gen}: Biomasse")

        self.ax2.clear()
        for z in self.world.zones:
            if self.world.history_coh[z.id]:
                self.ax2.plot(x_data, self.world.history_coh[z.id], label=z.name, color=z.color, ls='--', lw=1)
        self.ax2.set_ylabel("Koherens (IQ)")
        self.ax2.set_ylim(0, 1.1)
        self.ax2.grid(True, alpha=0.3)
        
        self.canvas.draw()

if __name__ == "__main__":
    root = tk.Tk()
    app = GTRCM_App(root)
    root.mainloop()