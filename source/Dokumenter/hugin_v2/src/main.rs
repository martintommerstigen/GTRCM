// src/main.rs

use eframe::egui;
use std::sync::Arc;
use std::net::UdpSocket;
use std::collections::HashMap;
use std::time::{Instant, Duration};

mod gpu_field;
use gpu_field::GpuField;

mod field_layout;
use field_layout::FieldLayout;

use relational_core::network::RelationalMessage;

#[repr(C)]
#[derive(Copy, Clone, Debug, bytemuck::Pod, bytemuck::Zeroable)]
struct CameraUniform {
    pos: [f32; 4],
    forward: [f32; 4],
    right: [f32; 4],
    up: [f32; 4],
}

struct Camera {
    pub pos: [f32; 3],
    pub yaw: f32,
    pub pitch: f32,
}

impl Camera {
    fn new() -> Self { Self { pos: [0.0, 0.0, -2500.0], yaw: 0.0, pitch: 0.0 } }
    fn update(&mut self, ctx: &egui::Context) {
        let dt = ctx.input(|i| i.stable_dt).min(0.1);
        ctx.input(|i| {
            let speed = if i.modifiers.shift { 4000.0 } else if i.modifiers.ctrl || i.modifiers.alt { 200.0 } else { 1000.0 } * dt;
            let (sy, cy) = self.yaw.sin_cos();
            let (sp, cp) = self.pitch.sin_cos();
            
            let f_x = sy * cp; let f_y = -sp; let f_z = cy * cp;
            let r_x = cy; let r_y = 0.0; let r_z = -sy;
            let u_x = sy * sp; let u_y = cp; let u_z = cy * sp;

            if i.key_down(egui::Key::W) { self.pos[0] += f_x * speed; self.pos[1] += f_y * speed; self.pos[2] += f_z * speed; }
            if i.key_down(egui::Key::S) { self.pos[0] -= f_x * speed; self.pos[1] -= f_y * speed; self.pos[2] -= f_z * speed; }
            if i.key_down(egui::Key::D) { self.pos[0] += r_x * speed; self.pos[1] += r_y * speed; self.pos[2] += r_z * speed; }
            if i.key_down(egui::Key::A) { self.pos[0] -= r_x * speed; self.pos[1] -= r_y * speed; self.pos[2] -= r_z * speed; }
            if i.key_down(egui::Key::E) { self.pos[0] += u_x * speed; self.pos[1] += u_y * speed; self.pos[2] += u_z * speed; }
            if i.key_down(egui::Key::Q) { self.pos[0] -= u_x * speed; self.pos[1] -= u_y * speed; self.pos[2] -= u_z * speed; }

            // Høyreklikk for å styre kameraet, frigjør venstreklikk/hover for scanner
            if i.pointer.secondary_down() {
                let delta = i.pointer.delta();
                self.yaw -= delta.x * 0.005;
                self.pitch -= delta.y * 0.005;
                self.pitch = self.pitch.clamp(-1.5, 1.5);
            }
        });
    }

    fn get_uniform(&self) -> CameraUniform {
        let (sy, cy) = self.yaw.sin_cos();
        let (sp, cp) = self.pitch.sin_cos();
        CameraUniform {
            pos: [self.pos[0], self.pos[1], self.pos[2], 0.0],
            forward: [sy * cp, -sp, cy * cp, 0.0],
            right: [cy, 0.0, -sy, 0.0],
            up: [sy * sp, cp, cy * sp, 0.0],
        }
    }
}

struct NodeData {
    idx: u32,
    last_seen: Instant,
    target_pos: [f32; 3],
    coherence: f32,
    tension: f32,
}

struct HuginAppV2 {
    gpu_field: Arc<GpuField>,
    camera: Camera,
    queue: Arc<wgpu::Queue>,
    
    socket: UdpSocket,
    node_map: HashMap<u128, NodeData>,
    next_idx: u32,
    node_count: u32,

    show_nodes: bool,
    show_web: bool,
    
    hovered_node: Option<(u128, f32, f32, [f32; 3])>,
}

impl HuginAppV2 {
    fn new(cc: &eframe::CreationContext<'_>) -> Self {
        let wgpu_state = cc.wgpu_render_state.as_ref().expect("WGPU må være aktivert!");
        let device = &wgpu_state.device;
        let queue = wgpu_state.queue.clone();

        let shader = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("gpu_field_shader"),
            source: wgpu::ShaderSource::Wgsl(include_str!("gpu_field.wgsl").into()),
        });

        let capacity = 5000;
        let gpu_field = GpuField::new(device, capacity, &shader, wgpu_state.target_format);

        let socket = UdpSocket::bind("0.0.0.0:4000").expect("Kunne ikke binde UDP socket");
        socket.set_nonblocking(true).ok();

        Self {
            gpu_field: Arc::new(gpu_field),
            camera: Camera::new(),
            queue,
            socket,
            node_map: HashMap::new(),
            next_idx: 0,
            node_count: 0,
            show_nodes: true,
            show_web: true,
            hovered_node: None,
        }
    }

    fn poll_network(&mut self) {
        let mut buf = [0u8; 2048];
        let mut packets = 0;

        while let Ok((size, _)) = self.socket.recv_from(&mut buf) {
            packets += 1;
            if packets > 4000 { break; }

            if let Ok(msg) = RelationalMessage::from_bytes(&buf[..size]) {
                if msg.header.coherence < 0.01 { continue; }

                let id = msg.header.node_id;
                let is_new = !self.node_map.contains_key(&id);
                
                // THE SINGULARITY FIX: Sender med id for å spre dem!
                let target_pos = FieldLayout::embed(id, &msg.vector.values);
                
                let mass = (msg.header.coherence * msg.header.markov_extent).max(0.1);
                let coherence = msg.header.coherence;
                let tension = msg.vector.values[2];

                let entry = self.node_map.entry(id).or_insert_with(|| {
                    let i = self.next_idx;
                    self.next_idx = (self.next_idx + 1) % (self.gpu_field.capacity as u32);
                    NodeData { idx: i, last_seen: Instant::now(), target_pos, coherence, tension }
                });
                
                entry.last_seen = Instant::now();
                entry.target_pos = target_pos;
                entry.coherence = coherence;
                entry.tension = tension;
                
                let idx = entry.idx;
                if idx + 1 > self.node_count { self.node_count = idx + 1; }

                let update_data: [f32; 8] = [
                    mass, coherence, tension, 0.0,                 
                    target_pos[0], target_pos[1], target_pos[2], 0.0 
                ];

                self.queue.write_buffer(&self.gpu_field.entity_buffer, (idx as u64) * 64 + 32, bytemuck::cast_slice(&update_data));

                if is_new {
                    let pos_data: [f32; 4] = [target_pos[0], target_pos[1], target_pos[2], 0.0];
                    self.queue.write_buffer(&self.gpu_field.entity_buffer, (idx as u64) * 64, bytemuck::cast_slice(&pos_data));
                }
            }
        }
    }

    fn cleanup_ghosts(&mut self) {
        let now = Instant::now();
        let timeout = Duration::from_secs(2);
        let mut dead_ids = Vec::new();

        for (&id, data) in &self.node_map {
            if now.duration_since(data.last_seen) > timeout {
                dead_ids.push(id);
                let zero_mass: [f32; 1] = [0.0];
                self.queue.write_buffer(&self.gpu_field.entity_buffer, (data.idx as u64) * 64 + 32, bytemuck::cast_slice(&zero_mass));
            }
        }
        for id in dead_ids { self.node_map.remove(&id); }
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

            for (&id, data) in &self.node_map {
                let p = data.target_pos;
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
                    self.hovered_node = Some((id, data.coherence, data.tension, data.target_pos));
                }
            }
        }
    }
}

struct FieldCallback {
    field: Arc<GpuField>,
    count: u32,
    show_nodes: bool,
    show_web: bool,
}

impl eframe::egui_wgpu::CallbackTrait for FieldCallback {
    fn prepare(&self, device: &wgpu::Device, _q: &wgpu::Queue, _s: &eframe::egui_wgpu::ScreenDescriptor, _e: &mut wgpu::CommandEncoder, _r: &mut eframe::egui_wgpu::CallbackResources) -> Vec<wgpu::CommandBuffer> {
        if self.count > 0 {
            let mut encoder = device.create_command_encoder(&wgpu::CommandEncoderDescriptor { label: Some("compute") });
            self.field.dispatch(&mut encoder, self.count);
            return vec![encoder.finish()];
        }
        vec![]
    }
    fn paint<'a>(&'a self, _info: egui::PaintCallbackInfo, render_pass: &mut wgpu::RenderPass<'a>, _resources: &'a eframe::egui_wgpu::CallbackResources) {
        if self.count == 0 { return; }
        render_pass.set_bind_group(0, &self.field.render_bind_group, &[]);
        if self.show_web {
            render_pass.set_pipeline(&self.field.render_web_pipeline);
            render_pass.set_vertex_buffer(0, self.field.link_buffer.slice(..));
            render_pass.draw_indirect(&self.field.indirect_buffer, 0);
        }
        if self.show_nodes {
            render_pass.set_pipeline(&self.field.render_pipeline);
            render_pass.set_vertex_buffer(0, self.field.screen_buffer.slice(..));
            render_pass.draw(0..4, 0..self.count);
        }
    }
}

impl eframe::App for HuginAppV2 {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        self.poll_network();
        self.cleanup_ghosts();
        self.camera.update(ctx);
        self.queue.write_buffer(&self.gpu_field.camera_buffer, 0, bytemuck::cast_slice(&[self.camera.get_uniform()]));

        egui::Window::new("GTRCM Observatory V2").show(ctx, |ui| {
            ui.heading("Kamera");
            ui.label("Høyreklikk + Dra: Se deg rundt");
            ui.label("WASD/QE: Fly rundt | Shift/Ctrl for hastighet");
            
            ui.separator();
            ui.heading("Visualisering");
            ui.checkbox(&mut self.show_nodes, "Vis Entity Noder");
            ui.checkbox(&mut self.show_web, "Vis The Relational Web");
            ui.label(format!("Oppdagede Entiteter: {}", self.node_map.len()));

            ui.separator();
            ui.heading("Deep Scan");
            if let Some((id, coh, ten, pos)) = self.hovered_node {
                ui.label(format!("ID: {}", id));
                ui.label(format!("Coherence: {:.3}", coh));
                ui.label(format!("Tension: {:.3}", ten));
                ui.label(format!("Pos: [{:.1}, {:.1}, {:.1}]", pos[0], pos[1], pos[2]));
            } else {
                ui.label("Pek på en stjerne...");
            }
        });

        egui::CentralPanel::default()
            .frame(egui::Frame::none().fill(egui::Color32::from_rgb(2, 2, 6)))
            .show(ctx, |_ui| {
                let (rect, _response) = _ui.allocate_exact_size(_ui.available_size(), egui::Sense::hover());
                
                self.update_scanner(ctx, rect);

                _ui.painter().add(eframe::egui_wgpu::Callback::new_paint_callback(
                    rect,
                    FieldCallback { field: self.gpu_field.clone(), count: self.node_count, show_nodes: self.show_nodes, show_web: self.show_web },
                ));
            });

        ctx.request_repaint();
    }
}

fn main() -> eframe::Result<()> {
    eframe::run_native("Hugin V2: Live", eframe::NativeOptions::default(), Box::new(|cc| Box::new(HuginAppV2::new(cc))))
}