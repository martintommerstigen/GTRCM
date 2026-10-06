use eframe::egui;
use relational_core::network::RelationalMessage;
use std::collections::HashMap;
use std::net::UdpSocket;

mod camera;
mod world_snapshot;
mod field_layout;

use camera::Camera;
use world_snapshot::WorldSnapshot;
use field_layout::FieldLayout;

pub struct HuginApp {
    socket: UdpSocket,
    messages: HashMap<u128, RelationalMessage>,
    camera: Camera,
    layout: FieldLayout,
    show_entities: bool,
    show_relations: bool,
    show_trails: bool,
    tracking_id: Option<usize>,
}

impl HuginApp {
    pub fn new() -> Self {
        let socket = UdpSocket::bind("127.0.0.1:4000").expect("bind hugin UDP");
        socket.set_nonblocking(true).expect("nonblocking");

        Self {
            socket,
            messages: HashMap::new(),
            camera: Camera::new(),
            layout: FieldLayout::new(),
            show_entities: true,
            show_relations: true,
            show_trails: true,
            tracking_id: None,
        }
    }

    fn poll_network(&mut self) {
        let mut buf = [0u8; 2048];

        loop {
            match self.socket.recv(&mut buf) {
                Ok(size) => {
                    if let Ok(msg) = RelationalMessage::from_bytes(&buf[..size]) {
                        self.messages.insert(msg.header.node_id, msg);
                    }
                }
                Err(ref e) if e.kind() == std::io::ErrorKind::WouldBlock => {
                    break; // ingen flere pakker denne frame
                }
                Err(e) => {
                    eprintln!("UDP recv error: {:?}", e);
                    break;
                }
            }
        }
    }
}

impl eframe::App for HuginApp {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        // 1. Sans verden
        self.poll_network();

        // 2. Konstruer snapshot fra relasjonelle meldinger
        let snapshot = WorldSnapshot::from_messages(self.messages.iter());

        // 3. Prosjiser node → entiteter
        self.layout.sync_from_snapshot(&snapshot, self.show_trails);

        // Kamera-kontroll: rotasjon + zoom = faktisk 3D opplevelse
        let response = egui::CentralPanel::default().show(ctx, |ui| {
            let rect = ui.max_rect();
            let center = rect.center();
            let painter = ui.painter();

            let response = ui.interact(rect, ui.id(), egui::Sense::drag());

            if response.dragged() {
                let delta = ctx.input(|i| i.pointer.delta());
                self.camera.yaw += delta.x * 0.004;
                self.camera.pitch = (self.camera.pitch - delta.y * 0.004).clamp(-1.5, 1.5);
                self.tracking_id = None;
            }

            ctx.input(|i| {
                let scroll = i.raw_scroll_delta.y;
                if scroll.abs() > 0.0 {
                    let (f, _, _) = self.camera.get_basis();
                    self.camera.pos = self.camera.pos + f * (scroll * 5.0);
                }
            });

            // ENTITETER
            if self.show_entities {
                for (idx, ent) in self.layout.entities.iter().enumerate() {
                    if let Some((pos, scale)) = self.camera.project(ent.pos, center) {
                        let color = egui::Color32::from_rgb(
                            (255.0 * (1.0 - ent.coherence)) as u8,
                            (255.0 * ent.coherence) as u8,
                            200,
                        );

                        painter.circle_filled(
                            pos,
                            (2.5 * scale * 0.05).clamp(1.0, 6.0),
                            color,
                        );

                        if self.tracking_id == Some(idx) {
                            painter.circle_stroke(
                                pos,
                                (6.0 * scale * 0.05).clamp(2.0, 15.0),
                                (1.0, egui::Color32::WHITE),
                            );
                        }

                        let click_rect = egui::Rect::from_center_size(pos, egui::vec2(8.0, 8.0));
                        if ui.interact(click_rect, ui.id().with(idx), egui::Sense::click()).clicked()
                        {
                            self.tracking_id = Some(idx);
                        }
                    }
                }
            }

            // RELASJONELT NETTVERK
            if self.show_relations {
                let ents = &self.layout.entities;
                for i in 0..ents.len() {
                    for j in (i + 1)..ents.len() {
                        let e1 = &ents[i];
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
                                    (0.5, egui::Color32::from_rgba_unmultiplied(0, 255, 200, alpha)),
                                );
                            }
                        }
                    }
                }
            }
        });

        // Sidepanel etter rendering (ren observasjon)
        egui::SidePanel::right("layers").show(ctx, |ui| {
            ui.heading("Hugin Observatory");
            ui.checkbox(&mut self.show_entities, "Entities");
            ui.checkbox(&mut self.show_relations, "Relational Web");
            ui.checkbox(&mut self.show_trails, "Slow Traces");
            if ui.button("Stop Tracking").clicked() {
                self.tracking_id = None;
            }
            ui.separator();
            ui.label(format!("Nodes: {}", snapshot.nodes.len()));
            ui.label(format!("Entities: {}", self.layout.entities.len()));
        });

        ctx.request_repaint();
    }
}

fn main() -> eframe::Result<()> {
    eframe::run_native(
        "Hugin: Relational Multiverse Observatory",
        eframe::NativeOptions { renderer: eframe::Renderer::Wgpu, ..Default::default() },
        Box::new(|_| Box::new(HuginApp::new())),
    )
}