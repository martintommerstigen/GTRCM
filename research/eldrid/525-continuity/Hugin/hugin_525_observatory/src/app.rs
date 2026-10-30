use std::sync::Arc;
use std::time::Instant;
use eframe::egui;

use crate::network::udp_listener::UdpListener;
use crate::perception::engine::PerceptionEngine;
use crate::perception::world_state::WorldState;
use crate::simulation::gpu_field::GpuField;
use crate::render::camera::Camera;
use crate::render::renderer::Renderer;

pub struct HuginApp {
    network: UdpListener,
    perception: PerceptionEngine,
    world: WorldState,
    
    gpu: Arc<GpuField>,
    queue: Arc<wgpu::Queue>,
    
    renderer: Renderer,
    camera: Camera,
    
    last_frame: Instant,
    total_time: f32, 
    
    // Telemetri-timer
    last_print: Instant,
    
    // UI Tilstand
    show_nodes: bool,
    show_web: bool,
    hovered_node: Option<(u128, f32, f32, [f32; 3])>,
}

impl HuginApp {
    pub fn new(cc: &eframe::CreationContext<'_>) -> Self {
        let wgpu = cc.wgpu_render_state.as_ref().expect("WGPU backend required");
        let gpu = Arc::new(GpuField::new(&wgpu.device, &wgpu.queue, wgpu.target_format));
        let renderer = Renderer::new(gpu.clone());

        Self {
            network: UdpListener::new(),
            perception: PerceptionEngine::new(),
            world: WorldState::new(),
            
            gpu,
            queue: wgpu.queue.clone(),
            
            renderer,
            camera: Camera::new(),
            
            last_frame: Instant::now(),
            total_time: 0.0,
            last_print: Instant::now(),
            
            show_nodes: true,
            show_web: true,
            hovered_node: None,
        }
    }

    fn update_scanner(&mut self, ctx: &egui::Context, rect: egui::Rect) {
        if let Some(mouse_pos) = ctx.input(|i| i.pointer.hover_pos()) {
            let (sy, cy) = self.camera.yaw.sin_cos();
            let (sp, cp) = self.camera.pitch.sin_cos();
            
            let forward = [sy * cp, -sp, cy * cp];
            let right = [cy, 0.0, -sy];
            let up = [sy * sp, cp, cy * sp];

            let center_x = rect.width() / 2.0;
            let center_y = rect.height() / 2.0;

            let mut closest_dist = 30.0; 
            self.hovered_node = None;

            for node in &self.world.nodes {
                let p = node.estimated_pos;
                let c = self.camera.pos;
                let v = [p[0] - c[0], p[1] - c[1], p[2] - c[2]];
                
                let depth = v[0]*forward[0] + v[1]*forward[1] + v[2]*forward[2];
                if depth < 1.0 { continue; } 

                let scale = 1000.0 / depth;
                let x_off = (v[0]*right[0] + v[1]*right[1] + v[2]*right[2]) * scale;
                let y_off = (v[0]*up[0] + v[1]*up[1] + v[2]*up[2]) * scale;

                let screen_x = rect.left() + center_x + (x_off / 1000.0) * center_x;
                let screen_y = rect.top() + center_y - (y_off / 1000.0) * center_y;

                let dx = screen_x - mouse_pos.x;
                let dy = screen_y - mouse_pos.y;
                let dist = (dx*dx + dy*dy).sqrt();

                if dist < closest_dist {
                    closest_dist = dist;
                    self.hovered_node = Some((node.id, node.coherence, node.tension, node.estimated_pos));
                }
            }
        }
    }
}

impl eframe::App for HuginApp {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        let now = Instant::now();
        let dt = now.duration_since(self.last_frame).as_secs_f32();
        self.last_frame = now;
        self.total_time += dt;

        let perturbations = self.network.read_packets();
        let received_count = perturbations.len();
        let visible_nodes = self.perception.process(perturbations, dt);
        self.world.update(visible_nodes);
        if received_count > 0 {
            println!(
                "[HUGIN525] observed_packets={} active_source_sessions={}",
                received_count,
                self.world.nodes.len()
            );
        }

        self.gpu.update_nodes(&self.queue, &self.world.nodes);
        
        self.camera.update(ctx);
        let camera_uniform = self.camera.get_uniform(self.total_time);
        self.queue.write_buffer(&self.gpu.camera_buffer, 0, bytemuck::cast_slice(&[camera_uniform]));

        // ------------------------------------------------
        // TRACE / TELEMETRI (Kjører 2 ganger i sekundet)
        // ------------------------------------------------
        if self.last_print.elapsed().as_secs_f32() > 0.5 {
            let active = self.world.nodes.len();
            if active > 1 {
                let id_0 = self.world.nodes[0].id;
                let id_1 = self.world.nodes[1].id;
                
                println!(
                    "[TRACE] Tid: {:05.1}s | Totalt: {} | Slot 0 ID: {} | Slot 1 ID: {}", 
                    self.total_time, active, id_0, id_1
                );
            }
            self.last_print = Instant::now();
        }

        // ------------------------------------------------
        // KONTROLLPANEL
        // ------------------------------------------------
        egui::Window::new("Hugin V4 Observatory").show(ctx, |ui| {
            ui.heading("Navigasjon");
            ui.label("Høyreklikk + Dra: Se deg rundt");
            ui.label("WASD/QE: Fly | Shift for hastighet");
            
            ui.separator();
            ui.heading("Filter & Visning");
            ui.checkbox(&mut self.show_nodes, "Vis Entiteter");
            ui.checkbox(&mut self.show_web, "Vis Relasjonsnettet");
            ui.label(format!("Aktive Noder: {}", self.world.nodes.len()));
            ui.label(format!("Simulasjonstid: {:.1}s", self.total_time));

            ui.separator();
            ui.heading("Deep Scan");
            if let Some((id, coh, ten, pos)) = self.hovered_node {
                ui.label(format!("ID: {}", id));
                ui.label(format!("Coherence: {:.3}", coh));
                ui.label(format!("Tension: {:.3}", ten));
                ui.label(format!("Pos: [{:.1}, {:.1}, {:.1}]", pos[0], pos[1], pos[2]));
            } else {
                ui.label("Pek på en stjerne for å scanne...");
            }
        });

        // ------------------------------------------------
        // TEGNING AV UNIVERSET
        // ------------------------------------------------
        egui::CentralPanel::default()
            .frame(egui::Frame::none().fill(egui::Color32::from_rgb(2, 2, 6)))
            .show(ctx, |ui| {
                let rect = ui.available_rect_before_wrap();
                
                self.update_scanner(ctx, rect);

                let renderer = self.renderer.clone();
                let node_count = self.world.nodes.len() as u32;

                let callback = eframe::egui_wgpu::Callback::new_paint_callback(
                    rect,
                    renderer.paint_callback(node_count, self.show_nodes, self.show_web),
                );

                ui.painter().add(callback);
            });

        ctx.request_repaint();
    }
}