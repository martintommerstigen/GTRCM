use eframe::egui;

use crate::core::Core;

pub struct App {
    core: Core,

    // manuell kontroll
    strength: f32,
    radius: f32,

    // sweep config
    sweep_running: bool,
    sweep_energy: f32,
    sweep_max: f32,
    sweep_step: f32,

    collide_count: u32,
    steps_after: u32,

    // runtime state
    step_counter: u32,
    current_collides: u32,

    // målinger
    max_clusters: usize,
    min_coh: f32,
}

impl App {
    pub fn new() -> Self {
        Self {
            core: Core::new(),

            strength: 20.0,
            radius: 0.3,

            sweep_running: false,
            sweep_energy: 1.0,
            sweep_max: 100.0,
            sweep_step: 2.0,

            collide_count: 3,
            steps_after: 200,

            step_counter: 0,
            current_collides: 0,

            max_clusters: 0,
            min_coh: 1.0,
        }
    }

    fn start_sweep(&mut self) {
        self.sweep_running = true;
        self.sweep_energy = 1.0;
        self.prepare_run();
    }

    fn prepare_run(&mut self) {
        self.core = Core::new();

        self.step_counter = 0;
        self.current_collides = 0;

        self.max_clusters = 0;
        self.min_coh = 1.0;
    }

    fn finish_run(&mut self) {
        println!(
            "E={} → max_clusters={}, min_coh={:.3}",
            self.sweep_energy,
            self.max_clusters,
            self.min_coh
        );

        self.sweep_energy += self.sweep_step;

        if self.sweep_energy > self.sweep_max {
            self.sweep_running = false;
            println!("✅ SWEEP DONE");
        } else {
            self.prepare_run();
        }
    }
}

impl eframe::App for App {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {

        // ----------------------------
        // SIMULATION LOOP
        // ----------------------------

        self.core.tick(0.016);

        // ----------------------------
        // SWEEP ENGINE
        // ----------------------------

        if self.sweep_running {

            // 🔥 Kjør kollisjoner først
            if self.current_collides < self.collide_count {

                self.core.inject_collider_pulse(
                    [0.0, 0.0],
                    self.sweep_energy,
                    self.radius,
                );

                self.current_collides += 1;

            } else {

                // mål over tid
                let clusters = self.core.count_clusters();
                let coh = self.core.global_coherence();

                if clusters > self.max_clusters {
                    self.max_clusters = clusters;
                }

                if coh < self.min_coh {
                    self.min_coh = coh;
                }

                self.step_counter += 1;

                if self.step_counter > self.steps_after {
                    self.finish_run();
                }
            }
        }

        // ----------------------------
        // UI
        // ----------------------------

        egui::SidePanel::left("control").show(ctx, |ui| {

            ui.heading("Collider");

            ui.add(egui::Slider::new(&mut self.strength, 1.0..=100.0).text("Energy"));
            ui.add(egui::Slider::new(&mut self.radius, 0.05..=1.0).text("Radius"));

            if ui.button("COLLIDE").clicked() {
                self.core.inject_collider_pulse([0.0, 0.0], self.strength, self.radius);
            }

            ui.separator();

            ui.heading("Sweep");

            ui.add(egui::Slider::new(&mut self.collide_count, 1..=10).text("Collisions"));
            ui.add(egui::Slider::new(&mut self.steps_after, 50..=500).text("Steps"));

            if ui.button("START SWEEP").clicked() {
                self.start_sweep();
            }

            if self.sweep_running {
                ui.label(format!("Running E={}", self.sweep_energy));
            }
        });

        // ----------------------------
        // RENDER
        // ----------------------------

        egui::CentralPanel::default().show(ctx, |ui| {

            let painter = ui.painter();
            let rect = ui.max_rect();
            let center = rect.center();

            let scale = 200.0;

            for n in &self.core.nodes {

                let x = center.x + n.pos[0] * scale;
                let y = center.y + n.pos[1] * scale;

                let color = egui::Color32::from_rgb(
                    (n.energy.min(1.0) * 255.0) as u8,
                    (n.coherence * 255.0) as u8,
                    255,
                );

                painter.circle_filled(
                    egui::pos2(x, y),
                    3.0,
                    color,
                );
            }
        });

        ctx.request_repaint();
    }
}