use eframe::egui;
use std::collections::HashMap;
use std::net::UdpSocket;
use std::sync::Arc;
use std::time::Instant;

mod gpu_field;
use gpu_field::GpuField;
mod field_layout;
use field_layout::FieldLayout;
use relational_core::network::RelationalMessage;

#[repr(C)]
#[derive(Copy, Clone, bytemuck::Pod, bytemuck::Zeroable)]
struct CameraUniform {
    pos: [f32; 4],
    forward: [f32; 4],
    right: [f32; 4],
    up: [f32; 4],
}

struct Camera {
    pos: [f32; 3],
    yaw: f32,
    pitch: f32,
}

impl Camera {
    fn new() -> Self { Self { pos: [0.0, 0.0, -2500.0], yaw: 0.0, pitch: 0.0 } }
    fn update(&mut self, ctx: &egui::Context) {
        let dt = ctx.input(|i| i.stable_dt).min(0.1);
        ctx.input(|i| {
            let speed = if i.modifiers.shift { 4000.0 } else if i.modifiers.ctrl { 200.0 } else { 1000.0 } * dt;
            let (sy, cy) = self.yaw.sin_cos();
            let (sp, cp) = self.pitch.sin_cos();
            let f = [sy * cp, -sp, cy * cp];
            let r = [cy, 0.0, -sy];
            let u = [sy * sp, cp, cy * sp];
            if i.key_down(egui::Key::W) { for j in 0..3 { self.pos[j] += f[j] * speed; } }
            if i.key_down(egui::Key::S) { for j in 0..3 { self.pos[j] -= f[j] * speed; } }
            if i.key_down(egui::Key::D) { for j in 0..3 { self.pos[j] += r[j] * speed; } }
            if i.key_down(egui::Key::A) { for j in 0..3 { self.pos[j] -= r[j] * speed; } }
            if i.key_down(egui::Key::E) { for j in 0..3 { self.pos[j] += u[j] * speed; } }
            if i.key_down(egui::Key::Q) { for j in 0..3 { self.pos[j] -= u[j] * speed; } }
            if i.pointer.secondary_down() {
                let delta = i.pointer.delta();
                self.yaw -= delta.x * 0.005;
                self.pitch = (self.pitch - delta.y * 0.005).clamp(-1.5, 1.5);
            }
        });
    }
    fn uniform(&self) -> CameraUniform {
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

struct NodeData { idx: u32, _last_seen: Instant }

struct HuginApp {
    gpu: Arc<GpuField>,
    queue: Arc<wgpu::Queue>,
    socket: UdpSocket,
    camera: Camera,
    node_map: HashMap<u128, NodeData>,
    next_idx: u32,
    node_count: u32,
}

impl HuginApp {
    fn new(cc: &eframe::CreationContext<'_>) -> Self {
        let rs = cc.wgpu_render_state.as_ref().unwrap();
        let shader = rs.device.create_shader_module(wgpu::ShaderModuleDescriptor { label: None, source: wgpu::ShaderSource::Wgsl(include_str!("gpu_field.wgsl").into()) });
        let gpu = GpuField::new(&rs.device, 5000, &shader, rs.target_format);
        let socket = UdpSocket::bind("0.0.0.0:4000").unwrap();
        socket.set_nonblocking(true).ok();
        Self { gpu: Arc::new(gpu), queue: rs.queue.clone(), socket, camera: Camera::new(), node_map: HashMap::new(), next_idx: 0, node_count: 0 }
    }
    fn poll_network(&mut self) {
        let mut buf = [0u8; 2048];
        while let Ok((size, _)) = self.socket.recv_from(&mut buf) {
            if let Ok(msg) = RelationalMessage::from_bytes(&buf[..size]) {
                let id = msg.header.node_id;
                if msg.header.coherence < 0.01 { continue; }
                let vec = msg.vector.values;
                let pos = FieldLayout::embed(id, &vec);
                let entry = self.node_map.entry(id).or_insert_with(|| {
                    let i = self.next_idx;
                    self.next_idx = (self.next_idx + 1) % 5000;
                    NodeData { idx: i, _last_seen: Instant::now() }
                });
                entry._last_seen = Instant::now();
                let idx = entry.idx;
                if idx + 1 > self.node_count { self.node_count = idx + 1; }
                self.queue.write_buffer(&self.gpu.entity_buffer, (idx as u64) * 64 + 32, bytemuck::cast_slice(&[msg.header.coherence, msg.header.coherence, vec[2], 0.0, pos[0], pos[1], pos[2], 0.0]));
                self.queue.write_buffer(&self.gpu.entity_buffer, (idx as u64) * 64, bytemuck::cast_slice(&[pos[0], pos[1], pos[2], 0.0]));
            }
        }
    }
}

struct FieldCallback { field: Arc<GpuField>, count: u32 }
impl eframe::egui_wgpu::CallbackTrait for FieldCallback {
    fn prepare(&self, _device: &wgpu::Device, _queue: &wgpu::Queue, _desc: &eframe::egui_wgpu::ScreenDescriptor, encoder: &mut wgpu::CommandEncoder, _resources: &mut eframe::egui_wgpu::CallbackResources) -> Vec<wgpu::CommandBuffer> {
        self.field.dispatch(encoder, self.count);
        vec![]
    }
    fn paint<'a>(&'a self, _info: egui::PaintCallbackInfo, render_pass: &mut wgpu::RenderPass<'a>, _resources: &'a eframe::egui_wgpu::CallbackResources) {
        self.field.render(render_pass, self.count);
    }
}

impl eframe::App for HuginApp {
    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {
        self.poll_network();
        self.camera.update(ctx);
        self.queue.write_buffer(&self.gpu.camera_buffer, 0, bytemuck::cast_slice(&[self.camera.uniform()]));
        egui::CentralPanel::default().show(ctx, |ui| {
            let (rect, _) = ui.allocate_exact_size(ui.available_size(), egui::Sense::hover());
            ui.painter().add(eframe::egui_wgpu::Callback::new_paint_callback(rect, FieldCallback { field: self.gpu.clone(), count: self.node_count }));
        });
        ctx.request_repaint();
    }
}

fn main() -> eframe::Result<()> {
    eframe::run_native("Hugin", eframe::NativeOptions::default(), Box::new(|cc| Box::new(HuginApp::new(cc))))
}