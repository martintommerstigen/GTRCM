use eframe::{egui, egui::{Color32, Vec2, Key}};
use ygdrasil::world::World;

mod camera;
mod world_snapshot;
mod field_layout;

use camera::{Camera, Vec3};
use world_snapshot::WorldSnapshot;
use field_layout::FieldLayout;

pub struct YgdrasilApp {
    world: World,
    camera: Camera,
    layout: FieldLayout,
}

impl YgdrasilApp {
    pub fn new() -> Self {
        Self { world: World::new(), camera: Camera::new(), layout: FieldLayout::new() }
    }
}

impl eframe::App for YgdrasilApp {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        let dt: f32 = 0.016;
        self.world.step(dt as f64);
        let snapshot = WorldSnapshot::from_world(&self.world);
        self.layout.rebuild_from_snapshot(&snapshot);

        egui::CentralPanel::default()
            .frame(egui::Frame::none().fill(Color32::from_rgb(4, 4, 10)))
            .show(ctx, |ui| {
                let rect = ui.max_rect();
                let center = rect.center();
                let painter = ui.painter();

                // Adaptive bevegelse
                let mut min_dist: f32 = 5000.0;
                for node in &self.layout.nodes {
                    min_dist = min_dist.min(self.camera.pos.dist(&node.pos3));
                }
                let speed: f32 = (min_dist * 0.05).clamp(0.5, 60.0);

                // Kontroll-logikk
                let (f, r, _) = self.camera.get_basis();
                if ui.interact(rect, ui.id(), egui::Sense::drag()).dragged() {
                    let delta = ctx.input(|i| i.pointer.delta());
                    self.camera.yaw += delta.x * 0.004;
                    self.camera.pitch = (self.camera.pitch - delta.y * 0.004).clamp(-1.5, 1.5);
                }

                ctx.input(|i| {
                    if i.key_down(Key::W) { self.camera.pos = self.camera.pos + f * speed; }
                    if i.key_down(Key::S) { self.camera.pos = self.camera.pos - f * speed; }
                    if i.key_down(Key::A) { self.camera.pos = self.camera.pos - r * speed; }
                    if i.key_down(Key::D) { self.camera.pos = self.camera.pos + r * speed; }
                    if i.key_down(Key::Q) { self.camera.pos.y += speed; }
                    if i.key_down(Key::E) { self.camera.pos.y -= speed; }
                    if i.key_pressed(Key::R) { self.camera = Camera::new(); }
                    let scroll = i.raw_scroll_delta.y;
                    if scroll.abs() > 0.0 { self.camera.pos = self.camera.pos + f * (scroll * speed * 0.1); }
                });

                // Rendering av felt og noder
                let mut render_nodes: Vec<_> = self.layout.nodes.iter()
                    .filter_map(|node| self.camera.project(node.pos3, center).map(|(pos, scale)| (node, pos, scale)))
                    .collect();

                render_nodes.sort_by(|a, b| b.2.partial_cmp(&a.2).unwrap_or(std::cmp::Ordering::Equal));

                for (node, pos, scale) in render_nodes {
                    let dist = self.camera.pos.dist(&node.pos3);

                    // 1. TEGN RELASJONS-VEVEN (FELTET)
                    if dist < 600.0 {
                        let step = if dist < 150.0 { 1 } else { 4 };
                        for i in (0..node.entities.len()).step_by(step) {
                            for j in (i + 1..node.entities.len().min(i + 15)).step_by(step) {
                                let e1 = &node.entities[i];
                                let e2 = &node.entities[j];
                                let resonance = 1.0 - (e1.coherence - e2.coherence).abs();
                                
                                if resonance > 0.92 {
                                    if let (Some((p1, _)), Some((p2, _))) = (self.camera.project(e1.pos, center), self.camera.project(e2.pos, center)) {
                                        let alpha = ((resonance - 0.92) * 1500.0).clamp(0.0, 160.0) as u8;
                                        painter.line_segment([p1, p2], (1.0, Color32::from_rgba_unmultiplied(0, 255, 220, alpha)));
                                    }
                                }
                            }
                        }
                    }

                    // 2. TEGN BIOME-MODUL (Aura)
                    painter.circle_filled(pos, node.radius * scale * 0.05, node.color.gamma_multiply(0.15));

                    // 3. TEGN ENTITETER (Partikler)
                    for ent in &node.entities {
                        if let Some((epos, escale)) = self.camera.project(ent.pos, center) {
                            let color = Color32::from_rgb(
                                (255.0 * (1.0 - ent.coherence)) as u8,
                                (255.0 * ent.coherence) as u8,
                                (200.0 * ent.energy) as u8
                            );
                            painter.circle_filled(epos, (2.5 * escale * 0.05).clamp(1.0, 5.0), color);
                        }
                    }
                    
                    if scale > 2.0 {
                        painter.text(pos + Vec2::DOWN * 30.0, egui::Align2::CENTER_TOP, &node.name, egui::FontId::proportional(16.0), Color32::WHITE);
                    }
                }
            });
        ctx.request_repaint();
    }
}

fn main() -> eframe::Result<()> {
    eframe::run_native("Ygdrasil: Relational Web", eframe::NativeOptions::default(), Box::new(|_| Box::new(YgdrasilApp::new())))
}