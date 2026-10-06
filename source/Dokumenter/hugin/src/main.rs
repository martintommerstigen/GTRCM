//main.rs
use eframe::egui;
use eframe::egui::{Color32, Pos2, Stroke};
use rayon::prelude::*; // Henter inn multitråding
use std::collections::{HashMap, VecDeque};
use std::net::UdpSocket;

use relational_core::network::RelationalMessage;

mod camera;
mod field_layout;

use camera::{Camera, Vec3};
use field_layout::FieldLayout;

const MAX_PACKETS_PER_FRAME: usize = 4000;

#[derive(Clone)]
struct NewtonState {
    pub velocity: Vec3,
    pub mass: f32,
    pub historical_coherence: f32,
}

#[derive(Clone)]
struct Node {
    pub pos: Vec3,
    pub target_pos: Vec3, // Hvor R6 vil ha noden (Krummet rom)
    pub coherence: f32,
    pub extent: f32,
    pub tension: f32,
    pub physics: NewtonState,
    pub trace: VecDeque<Vec3>, // SLOW TRACE (Historiske posisjoner)
}

#[derive(Clone)]
struct LinkTrace {
    a: Vec3,
    b: Vec3,
    life: f32, // Styrer alpha/synlighet for THE WEB
}

struct HuginApp {
    socket: UdpSocket,
    nodes: HashMap<u128, Node>,
    camera: Camera,
    link_traces: VecDeque<LinkTrace>, // THE RELATIONAL WEB

    show_nodes: bool,
    show_web: bool,
    show_node_traces: bool,
    link_trace_max: usize,
}

impl HuginApp {
    fn new() -> Self {
        let socket = UdpSocket::bind("0.0.0.0:4000").expect("UDP fail");
        socket.set_nonblocking(true).ok();

        Self {
            socket,
            nodes: HashMap::new(),
            camera: Camera::new(),
            link_traces: VecDeque::new(),
            show_nodes: true,
            show_web: true,
            show_node_traces: true,
            link_trace_max: 4000,
        }
    }

    fn update_network(&mut self) {
        let mut buf = [0u8; 2048];
        let mut packets = 0;

        while let Ok((size, _)) = self.socket.recv_from(&mut buf) {
            packets += 1;
            if packets > MAX_PACKETS_PER_FRAME {
                break;
            }

            if let Ok(msg) = RelationalMessage::from_bytes(&buf[..size]) {
                let id = msg.header.node_id;
                
                // Embedder noden i det krummede relasjonsrommet
                let target_pos = FieldLayout::embed(&msg.vector.values);
                let tension = msg.vector.values[2]; 

                let node = self.nodes.entry(id).or_insert_with(|| Node {
                    pos: target_pos,
                    target_pos,
                    coherence: msg.header.coherence,
                    extent: msg.header.markov_extent,
                    tension,
                    physics: NewtonState {
                        velocity: Vec3::zero(),
                        mass: 1.0,
                        historical_coherence: 0.1,
                    },
                    trace: VecDeque::new(),
                });

                node.target_pos = target_pos;
                node.coherence = msg.header.coherence;
                node.extent = msg.header.markov_extent;
                node.tension = tension;
            }
        }
    }

    fn apply_physics(&mut self, dt: f32) {
        let gravity_pull = 150.0;
        let spring_stiffness = 0.08;
        let rest_length = 60.0;
        let show_traces = self.show_web;

        let len = self.nodes.len();
        if len == 0 { return; }

        // 1. FLATT MINNE: Gjør det lynraskt for CPU-kjernene å lese data
        let mut ids = Vec::with_capacity(len);
        let mut nodes_flat = Vec::with_capacity(len);

        for (id, node) in self.nodes.iter_mut() {
            // Masse-dynamikk og lekkasje
            node.physics.historical_coherence =
                (node.physics.historical_coherence * 0.995) + (node.coherence * dt);
            node.physics.mass = (node.physics.historical_coherence * node.extent).max(0.1);

            // Kvadratisk friksjon (skaper faseovergangen mellom gass og bane)
            let friction = 0.8 + 0.19 * (node.coherence * node.coherence);
            node.physics.velocity = node.physics.velocity * friction;

            ids.push(*id);
            nodes_flat.push(node.clone());
        }

        // 2. PARALLELL N-BODY OG KURAMOTO-FJÆRER
        // Rayon deler ut jobben til alle prosessorkjerner
        let results: Vec<(Vec3, Vec<LinkTrace>)> = (0..len).into_par_iter().map(|i| {
            let a = &nodes_flat[i];

            // Anker-kraft: Drar noden mot sin sanne plass i R6-manifolden
            let target_dir = a.target_pos - a.pos;
            let mut force_acc = target_dir * a.tension * 0.5;

            let mut local_traces = Vec::new();

            for j in 0..len {
                if i == j { continue; }
                let b = &nodes_flat[j];

                let dir = b.pos - a.pos;
                // Øker "kjernen" til 100.0. Dette hindrer den matematiske singulariteten.
                let dist_sq = dir.dist2(Vec3::zero()) + 100.0;

                // Newtonsk Gravitasjon
                let mut force_mag = gravity_pull * (a.physics.mass * b.physics.mass) / dist_sq;

                // THE RELATIONAL WEB: Tensor-fjærer med Kuramoto fase-lås
                // Kutter dyre regneoperasjoner hvis nodene er langt unna
                if dist_sq < 250_000.0 {
                    // SAFEGUARD mot negativ kvadratrot
                    let mutual_coherence = (a.coherence * b.coherence).max(0.0).sqrt();
                    let mutual_tension = (a.tension * b.tension).max(0.0).sqrt();

                    // Må ha koherens og spenning for å koble seg sammen
                    if mutual_coherence > 0.3 && mutual_tension > 0.05 {
                        let dist = dist_sq.sqrt();
                        
                        // Fase-lås: Demper fjæren hvis de er "ute av fase"
                        let phase_diff = (a.coherence - b.coherence).abs();
                        let phase_lock = (-phase_diff * phase_diff * 8.0).exp();

                        let displacement = dist - rest_length;
                        let spring_f = displacement * spring_stiffness * mutual_coherence * phase_lock;

                        force_mag += spring_f;

                        // Genererer THE WEB for visualisering (kun én vei for å unngå doble linjer)
                        if i < j && show_traces && spring_f.abs() > 0.5 {
                            local_traces.push(LinkTrace {
                                a: a.pos,
                                b: b.pos,
                                life: mutual_coherence,
                            });
                        }
                    }
                }

                let dist_for_norm = dist_sq.sqrt();
                force_acc = force_acc + ((dir / dist_for_norm) * force_mag);
            }

            (force_acc, local_traces)
        }).collect();

        // 3. INTEGRASJON OG OPPDATERING
        let mut new_link_traces = Vec::new();
        let max_velocity = 5000.0; // The Janitor: Hindrer termisk uendelighet

        for i in 0..len {
            let id = ids[i];
            let (force, traces) = &results[i];
            let node = self.nodes.get_mut(&id).unwrap();

            // Semi-Implisitt Euler
            let accel = *force * (1.0 / node.physics.mass);
            node.physics.velocity = node.physics.velocity + (accel * dt);
            
            // Fartsgrense (The Janitor)
            node.physics.velocity.x = node.physics.velocity.x.clamp(-max_velocity, max_velocity);
            node.physics.velocity.y = node.physics.velocity.y.clamp(-max_velocity, max_velocity);
            node.physics.velocity.z = node.physics.velocity.z.clamp(-max_velocity, max_velocity);

            node.pos = node.pos + (node.physics.velocity * dt);

            // NAN-SCRUBBER: Hvis farten eller posisjonen knekker, nullstill noden.
            if node.pos.x.is_nan() || node.physics.velocity.x.is_nan() {
                node.pos = node.target_pos;
                node.physics.velocity = Vec3::zero();
            }

            // SLOW TRACE (Sporer banen til tyngre objekter)
            node.trace.push_back(node.pos);
            if node.trace.len() > 15 {
                node.trace.pop_front();
            }

            new_link_traces.extend(traces.clone());
        }

        // Administrer fade-out på the Web
        for t in &mut self.link_traces {
            t.life *= 0.90;
        }
        self.link_traces.extend(new_link_traces);
        self.link_traces.retain(|t| t.life > 0.05);
        while self.link_traces.len() > self.link_trace_max {
            self.link_traces.pop_front();
        }
    }
}

impl eframe::App for HuginApp {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        let dt = ctx.input(|i| i.stable_dt).min(0.1);

        self.update_network();
        self.apply_physics(dt);
        self.camera.update(ctx);

        egui::CentralPanel::default()
            .frame(egui::Frame::none().fill(Color32::from_rgb(2, 2, 6)))
            .show(ctx, |ui| {
                let painter = ui.painter();
                let center = ui.max_rect().center();

                // TEGNER THE RELATIONAL WEB
                if self.show_web {
                    for link in &self.link_traces {
                        if let (Some((p1, _)), Some((p2, _))) = (
                            self.camera.project(link.a, center),
                            self.camera.project(link.b, center),
                        ) {
                            let alpha = (link.life * 100.0) as u8;
                            painter.line_segment(
                                [p1, p2],
                                Stroke::new(
                                    1.0,
                                    Color32::from_rgba_unmultiplied(140, 200, 255, alpha),
                                ),
                            );
                        }
                    }
                }

                // Dybdesortering av noder for riktig 3D-effekt
                let mut projected: Vec<(f32, Pos2, &Node)> = self.nodes
                    .values()
                    .filter_map(|n| {
                        self.camera.project(n.pos, center).map(|(p, s)| (1.0 / s, p, n))
                    })
                    .collect();

                // SAFEGUARD mot NaN krasj
                projected.sort_by(|a, b| a.0.partial_cmp(&b.0).unwrap_or(std::cmp::Ordering::Equal));

                if self.show_nodes {
                    for (depth, screen_pos, node) in &projected {
                        // Noder med høyere GTRCM-masse tegnes større
                        let visual_radius = (node.physics.mass * 2.0).clamp(2.0, 50.0) / *depth;

                        // SAFEGUARD: Hindrer u8-overflow (og ny krasj) hvis coh / mass er for høy.
                        let red = (node.coherence * 200.0).clamp(0.0, 255.0) as u8;
                        let green = (100.0 + node.physics.mass * 3.0).clamp(0.0, 255.0) as u8;
                        
                        let color = Color32::from_rgb(red, green, 255);

                        painter.circle_filled(*screen_pos, visual_radius.max(1.0), color);

                        // TEGNER SLOW TRACE (Gravitasjonsbaner)
                        if self.show_node_traces && *depth < 1000.0 {
                            let mut last_p: Option<Pos2> = None;
                            for &t_pos in node.trace.iter() {
                                if let Some((p, _)) = self.camera.project(t_pos, center) {
                                    if let Some(lp) = last_p {
                                        painter.line_segment(
                                            [lp, p],
                                            Stroke::new(1.0, color.gamma_multiply(0.3)),
                                        );
                                    }
                                    last_p = Some(p);
                                }
                            }
                        }
                    }
                }

                // Kontrollpanel
                egui::Window::new("GTRCM Observatory").show(ctx, |ui| {
                    ui.checkbox(&mut self.show_nodes, "Show Coherence Nodes");
                    ui.checkbox(&mut self.show_web, "Show Tensor Web");
                    ui.checkbox(&mut self.show_node_traces, "Orbital Traces (Slow Trace)");
                    ui.label(format!("Entities: {}", self.nodes.len()));
                    ui.label(format!("Active Web Links: {}", self.link_traces.len()));
                });
            });

        ctx.request_repaint();
    }
}

fn main() -> eframe::Result<()> {
    eframe::run_native(
        "Hugin",
        eframe::NativeOptions::default(),
        Box::new(|_| Box::new(HuginApp::new())),
    )
}