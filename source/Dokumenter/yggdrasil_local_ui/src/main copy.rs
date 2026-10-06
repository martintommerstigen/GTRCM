use eframe::{egui, egui::{Color32, Vec2}};
use yggdrasil::world::World;

mod camera;
mod world_snapshot;
mod field_layout;

use camera::{Camera, Vec3};
use world_snapshot::WorldSnapshot;
use field_layout::FieldLayout;

pub struct yggdrasilApp {
    world: World,
    camera: Camera,
    layout: FieldLayout,
    show_entities: bool,
    show_relations: bool,
    show_trails: bool,
    use_cluster_colors: bool,
    tracking_id: Option<usize>,
}

impl yggdrasilApp {
    pub fn new() -> Self {
        Self {
            world: World::new(),
            camera: Camera::new(),
            layout: FieldLayout::new(),
            show_entities: true,
            show_relations: true,
            show_trails: true,
            use_cluster_colors: false,
            tracking_id: None,
        }
    }
}

impl eframe::App for yggdrasilApp {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        let dt: f32 = 0.016;

        // Universets egen dynamikk
        self.world.step(dt as f64);

        // Ren observasjon av nåtiden
        let snapshot = WorldSnapshot::from_world(&self.world);

        // Ren projeksjon til visuell struktur
        self.layout.sync_from_snapshot(&snapshot, self.show_trails);

        if let Some(idx) = self.tracking_id {
            if let Some(target) = self.layout.entities.get(idx) {
                let focus_pos = target.pos + Vec3 { x: 0.0, y: 50.0, z: 150.0 };
                self.camera.pos = self.camera.pos.lerp(focus_pos, 0.1);
            }
        }

        egui::SidePanel::right("layers").show(ctx, |ui| {
            ui.heading("GTRCM Layers");
            ui.checkbox(&mut self.show_entities, "Entities");
            ui.checkbox(&mut self.show_relations, "Relational Web");
            ui.checkbox(&mut self.show_trails, "Slow Traces");
            ui.checkbox(&mut self.use_cluster_colors, "Cluster Coloring");
            if ui.button("Stop Tracking").clicked() {
                self.tracking_id = None;
            }
            ui.separator();
            ui.label(format!("Total Pop: {}", self.layout.entities.len()));
        });

        egui::CentralPanel::default()
            .frame(egui::Frame::none().fill(Color32::from_rgb(2, 2, 7)))
            .show(ctx, |ui| {
                let rect = ui.max_rect();
                let center = rect.center();
                let painter = ui.painter();

                let (f, r, _) = self.camera.get_basis();
                let response = ui.interact(rect, ui.id(), egui::Sense::drag());
                if response.dragged() {
                    let delta = ctx.input(|i| i.pointer.delta());
                    self.camera.yaw += delta.x * 0.004;
                    self.camera.pitch = (self.camera.pitch - delta.y * 0.004).clamp(-1.5, 1.5);
                    self.tracking_id = None;
                }

                ctx.input(|i| {
                    let mut move_dist = 500.0;
                    if let Some(ent) = self.layout.entities.first() {
                        move_dist = self.camera.pos.dist(&ent.pos);
                    }
                    let speed = (move_dist * 0.05).clamp(0.5, 50.0);

                    if i.key_down(egui::Key::W) { self.camera.pos.y += speed; }
                    if i.key_down(egui::Key::S) { self.camera.pos.y -= speed; }
                    if i.key_down(egui::Key::A) { self.camera.pos = self.camera.pos - r * speed; }
                    if i.key_down(egui::Key::D) { self.camera.pos = self.camera.pos + r * speed; }

                    let scroll = i.raw_scroll_delta.y;
                    if scroll.abs() > 0.0 {
                        self.camera.pos = self.camera.pos + f * (scroll * speed * 0.1);
                    }
                });

                // Trails (historisk projeksjon, ikke fysikk)
                if self.show_trails {
                    for trail in &self.layout.trails {
                        let (s1, s2) = trail.points.as_slices();
                        for slice in [s1, s2] {
                            for window in slice.windows(2) {
                                if let (Some((p1, _)), Some((p2, _))) =
                                    (self.camera.project(window[0], center),
                                     self.camera.project(window[1], center))
                                {
                                    painter.line_segment(
                                        [p1, p2],
                                        (1.0, Color32::from_rgba_unmultiplied(80, 80, 255, 25)),
                                    );
                                }
                            }
                        }
                    }
                }

                // RELASJONERING SOM VERB (ren avledning, ingen state-endring)
                if self.show_relations {
                    let ents = &self.layout.entities;
                    for i in 0..ents.len() {
                        let e1 = &ents[i];
                        for j in (i + 1)..ents.len() {
                            let e2 = &ents[j];

                            let dist = e1.pos.dist(&e2.pos).max(1.0);
                            let coherence_res = 1.0 - (e1.coherence - e2.coherence).abs();
                            let spatial = (1.0 / (1.0 + dist * 0.002)).clamp(0.0, 1.0);
                            let strength = (coherence_res * spatial).clamp(0.0, 1.0);

                            if strength > 0.9 {
                                if let (Some((p1, _)), Some((p2, _))) =
                                    (self.camera.project(e1.pos, center),
                                     self.camera.project(e2.pos, center))
                                {
                                    let alpha = (strength * 120.0) as u8;
                                    painter.line_segment(
                                        [p1, p2],
                                        (0.5, Color32::from_rgba_unmultiplied(0, 255, 200, alpha)),
                                    );
                                }
                            }
                        }
                    }
                }

                // Entiteter
                if self.show_entities {
                    for (idx, ent) in self.layout.entities.iter().enumerate() {
                        if let Some((pos, scale)) = self.camera.project(ent.pos, center) {
                            let color = if self.use_cluster_colors {
                                let cluster = (ent.coherence * 5.0) as u8;
                                match cluster {
                                    0 => Color32::LIGHT_BLUE,
                                    1 => Color32::LIGHT_GREEN,
                                    2 => Color32::GOLD,
                                    3 => Color32::LIGHT_RED,
                                    _ => Color32::WHITE,
                                }
                            } else {
                                Color32::from_rgb(
                                    (255.0 * (1.0 - ent.coherence)) as u8,
                                    (255.0 * ent.coherence) as u8,
                                    200,
                                )
                            };

                            if self.tracking_id == Some(idx) {
                                painter.circle_filled(
                                    pos,
                                    (6.0 * scale * 0.05).clamp(2.0, 15.0),
                                    Color32::from_rgba_unmultiplied(255, 255, 255, 100),
                                );
                            }

                            let resp = ui.interact(
                                egui::Rect::from_center_size(pos, Vec2::splat(scale * 0.1)),
                                ui.id().with(idx),
                                egui::Sense::click(),
                            );
                            if resp.clicked() {
                                self.tracking_id = Some(idx);
                            }

                            painter.circle_filled(
                                pos,
                                (2.5 * scale * 0.05).clamp(1.0, 5.0),
                                color,
                            );
                        }
                    }
                }
            });

        ctx.request_repaint();
    }
}

fn main() -> eframe::Result<()> {
    eframe::run_native(
        "yggdrasil: Relational Observatory",
        eframe::NativeOptions { renderer: eframe::Renderer::Wgpu, ..Default::default() },
        Box::new(|_| Box::new(yggdrasilApp::new())),
    )
}