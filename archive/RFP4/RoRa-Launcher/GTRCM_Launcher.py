import tkinter as tk
from tkinter import filedialog, messagebox, ttk
import torch
import os
import sys
import time
import threading

class AgentSlot:
    def __init__(self, agent_id, frame, launcher):
        self.agent_id = agent_id
        self.frame = frame
        self.launcher = launcher
        
        self.ra_path = None
        self.ro_path = None
        self.ra_instance = None
        self.ro_instance = None
        self.running = False
        self.thread = None

        self.create_ui()

    def create_ui(self):
        self.card = tk.LabelFrame(self.frame, text=f" Agent Cluster #{self.agent_id} ", font=("Arial", 10, "bold"), fg="#b4befe", bg="#181825", bd=2, relief="groove")
        self.card.pack(fill="x", padx=10, pady=5)

        self.close_btn = tk.Button(self.card, text="X", font=("Arial", 8, "bold"), bg="#f38ba8", fg="#11111b", bd=0, padx=5, command=self.destroy)
        self.close_btn.place(relx=1.0, rely=0.0, anchor="ne", x=-5, y=2)

        self.ra_btn = tk.Button(self.card, text="Last .ra (App)", font=("Arial", 9), bg="#89b4fa", command=self.load_ra)
        self.ra_btn.grid(row=0, column=0, padx=5, pady=10)
        self.ra_lbl = tk.Label(self.card, text="Tom celle", font=("Arial", 9, "italic"), fg="#f38ba8", bg="#181825")
        self.ra_lbl.grid(row=0, column=1, padx=5, pady=10, sticky="w")

        self.ro_btn = tk.Button(self.card, text="Last .ro (Linse)", font=("Arial", 9), bg="#f9e2af", command=self.load_ro)
        self.ro_btn.grid(row=0, column=2, padx=5, pady=10)
        self.ro_lbl = tk.Label(self.card, text="Blind", font=("Arial", 9, "italic"), fg="#a6adc8", bg="#181825")
        self.ro_lbl.grid(row=0, column=3, padx=5, pady=10, sticky="w")

        self.metrics_lbl = tk.Label(self.card, text="Effekt: --- W | Gap: ---", font=("Courier", 10, "bold"), fg="#a6e3a1", bg="#181825")
        self.metrics_lbl.grid(row=1, column=0, columnspan=4, padx=5, pady=5, sticky="w")

    def load_ra(self):
        path = filedialog.askopenfilename(filetypes=[("GTRCM Relational App (*.ra)", "*.*")])
        if path:
            self.ra_path = path
            self.ra_lbl.config(text=os.path.basename(path), fg="#a6e3a1", font=("Arial", 9, "bold"))

    def load_ro(self):
        path = filedialog.askopenfilename(filetypes=[("GTRCM Relational Observer (*.ro)", "*.*")])
        if path:
            self.ro_path = path
            self.ro_lbl.config(text=os.path.basename(path), fg="#a6e3a1", font=("Arial", 9, "bold"))

    def start(self):
        if not self.ra_path:
            return
        try:
            with open(self.ra_path, "r", encoding="utf-8") as f:
                ra_code = f.read()
            context_ra = {}
            exec(ra_code, context_ra, context_ra)
            
            if "RelationalApplication" in context_ra:
                self.ra_instance = context_ra["RelationalApplication"](capacity_N=64)
            else:
                raise NameError("Fant ikke klassen 'RelationalApplication' i .ra-filen.")

            if self.ro_path:
                with open(self.ro_path, "r", encoding="utf-8") as f:
                    ro_code = f.read()
                context_ro = {}
                exec(ro_code, context_ro, context_ro)
                
                if "RelationalObserver" in context_ro:
                    self.ro_instance = context_ro["RelationalObserver"]()
                else:
                    raise NameError("Fant ikke klassen 'RelationalObserver' i .ro-filen.")
            else:
                self.ro_instance = None

            self.running = True
            self.thread = threading.Thread(target=self.loop, daemon=True)
            self.thread.start()
        except Exception as e:
            self.launcher.log(f"[FEIL Cluster #{self.agent_id}]: {str(e)}")

    def stop(self):
        self.running = False

    def destroy(self):
        self.stop()
        self.card.destroy()
        self.launcher.agents.remove(self)
        self.launcher.log(f"[LAB] Cluster #{self.agent_id} koblet ut og fjernet.")

    def loop(self):
        while self.running:
            try:
                self.ra_instance.step()

                if self.ro_instance:
                    # Direkte, ren kobling mot kjernens measure_density
                    rho_live = self.ra_instance.measure_density()
                    env_flux, _ = self.ra_instance.read_hardware_sensor()
                    telemetri = self.ro_instance.observe(self.ra_instance, env_flux)
                    
                    metrics_text = f"Effekt: {telemetri['watts']:.1f}W | Gap: {telemetri['gap']:.6f}"
                    self.launcher.root.after(0, self.metrics_lbl.config, {"text": metrics_text})
                    self.launcher.root.after(0, self.launcher.log, f"[Cluster #{self.agent_id}] {telemetri['log_text']}")
                else:
                    self.launcher.root.after(0, self.metrics_lbl.config, {"text": "Effekt: --- W | SENSOR LÅST (Mangler .ro)"})
            except Exception as loop_error:
                self.launcher.root.after(0, self.launcher.log, f"[FEIL Løkke Cluster #{self.agent_id}]: {str(loop_error)}")
                self.running = False

            time.sleep(0.12)


class GTRCMMultiLauncher:
    def __init__(self, root):
        self.root = root
        self.root.title("GTRCM Matrix Laboratory v3.5")
        self.root.geometry("1000x700")
        self.root.configure(bg="#1e1e2e")
        
        self.agents = []
        self.agent_counter = 0
        self.create_layout()

    def create_layout(self):
        title = tk.Label(self.root, text="GTRCM MULTI-AGENT QUANTUM LAB", font=("Courier", 18, "bold"), fg="#cdd6f4", bg="#1e1e2e")
        title.pack(pady=10)

        main_frame = tk.Frame(self.root, bg="#1e1e2e")
        main_frame.pack(fill="both", expand=True, padx=15, pady=5)

        left_panel = tk.Frame(main_frame, bg="#1e1e2e", width=450)
        left_panel.pack(side="left", fill="both", expand=True, padx=5)

        ctrl_bar = tk.Frame(left_panel, bg="#1e1e2e")
        ctrl_bar.pack(fill="x", pady=5)
        
        add_btn = tk.Button(ctrl_bar, text="+ Legg til Agent", font=("Arial", 10, "bold"), bg="#a6e3a1", fg="#11111b", command=self.add_agent_slot)
        add_btn.pack(side="left", padx=5)

        canvas = tk.Canvas(left_panel, bg="#1e1e2e", bd=0, highlightthickness=0)
        self.agent_scroll_frame = tk.Frame(canvas, bg="#1e1e2e")
        myscrollbar = tk.Scrollbar(left_panel, orient="vertical", command=canvas.yview)
        canvas.configure(yscrollcommand=myscrollbar.set)

        myscrollbar.pack(side="right", fill="y")
        canvas.pack(side="left", fill="both", expand=True)
        canvas.create_window((0, 0), window=self.agent_scroll_frame, anchor="nw")

        self.agent_scroll_frame.bind("<Configure>", lambda e: canvas.configure(scrollregion=canvas.bbox("all")))

        right_panel = tk.LabelFrame(main_frame, text=" Samlet Spektral Observatorium ", font=("Arial", 11, "bold"), fg="#f9e2af", bg="#1e1e2e")
        right_panel.pack(side="right", fill="both", expand=True, padx=5)

        self.log_box = tk.Text(right_panel, font=("Courier", 9), bg="#11111b", fg="#a6adc8", bd=0)
        self.log_box.pack(side="left", fill="both", expand=True, padx=5, pady=5)

        log_scroll = tk.Scrollbar(right_panel, command=self.log_box.yview)
        log_scroll.pack(side="right", fill="y")
        self.log_box.config(yscrollcommand=log_scroll.set)

        bunn_frame = tk.Frame(self.root, bg="#1e1e2e")
        bunn_frame.pack(fill="x", padx=15, pady=15)

        self.start_all_btn = tk.Button(bunn_frame, text="START MATRISE-FLUKS", font=("Arial", 12, "bold"), bg="#a6e3a1", fg="#11111b", height=2, width=22, command=self.start_all)
        self.start_all_btn.pack(side="left", padx=5)

        self.stop_all_btn = tk.Button(bunn_frame, text="GLOBAL DVALE", font=("Arial", 12, "bold"), bg="#f38ba8", fg="#11111b", height=2, width=22, command=self.stop_all)
        self.stop_all_btn.pack(side="left", padx=5)

        self.add_agent_slot()

    def add_agent_slot(self):
        self.agent_counter += 1
        slot = AgentSlot(self.agent_counter, self.agent_scroll_frame, self)
        self.agents.append(slot)
        self.log(f"[LAB] Cluster #{self.agent_counter} initialisert i rutenettet.")

    def log(self, message):
        self.log_box.insert(tk.END, message + "\n")
        self.log_box.see(tk.END)

    def start_all(self):
        self.log("\n" + "="*80 + "\n[MATRISE] Fyrer opp samtlige agenter...")
        for agent in self.agents:
            agent.start()

    def stop_all(self):
        self.log("[MATRISE] Global dvale aktivert.")
        for agent in self.agents:
            agent.stop()

if __name__ == "__main__":
    root = tk.Tk()
    app = GTRCMMultiLauncher(root)
    root.mainloop()