use std::sync::Arc;
use std::time::Instant;
use eframe::egui;

use crate::network::udp_listener::UdpListener;
use crate::perception::engine::PerceptionEngine;
use crate::perception::world_state::WorldState;
use crate::simulation::gpu_field::GpuField;
use crate::render::renderer::Renderer;

pub struct HuginApp {
    network: UdpListener,
    perception: PerceptionEngine,
    world: WorldState,

    gpu: Arc<GpuField>,
    renderer: Renderer,

    last_frame: Instant,
}

impl HuginApp {

    pub fn new(cc: &eframe::CreationContext<'_>) -> Self {

        let wgpu = cc.wgpu_render_state.as_ref().unwrap();

        let gpu = Arc::new(GpuField::new(
            &wgpu.device,
            wgpu.queue.clone(),
        ));

        let renderer = Renderer::new(
            &wgpu.device,
            wgpu.target_format,
            gpu.clone(),
        );

        Self {
            network: UdpListener::new(),
            perception: PerceptionEngine::new(),
            world: WorldState::new(),

            gpu,
            renderer,

            last_frame: Instant::now(),
        }
    }
}

impl eframe::App for HuginApp {

    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {

        let now = Instant::now();
        let dt = now.duration_since(self.last_frame).as_secs_f32();
        self.last_frame = now;

        // ----------------------------------
        // PIPELINE
        // ----------------------------------
        let perturbations = self.network.read_packets();

        println!("PERTURBATIONS: {}", perturbations.len());

        let nodes = self.perception.process(perturbations, dt);

        self.world.update(nodes);

        self.gpu.update_nodes(&self.world.nodes);

        // ----------------------------------
        // OBSERVATORY
        // ----------------------------------
        egui::SidePanel::left("obs").show(ctx, |ui| {

            ui.heading("FIELD");

            ui.label(format!("cells      : {}", self.perception.field_cell_count()));
            ui.label(format!("visible    : {}", self.perception.last_node_count));
            ui.label(format!("avg_energy : {:.6}", self.perception.last_avg_energy));
            ui.label(format!("max_energy : {:.6}", self.perception.last_max_energy));

        });

        // ----------------------------------
        // RENDER
        // ----------------------------------
        egui::CentralPanel::default().show(ctx, |ui| {

            let rect = ui.available_rect_before_wrap();

            let callback = eframe::egui_wgpu::Callback::new_paint_callback(
                rect,
                self.renderer.paint_callback(
                    self.world.nodes.len() as u32 // 🔥 FIX
                ),
            );

            ui.painter().add(callback);
        });

        ctx.request_repaint();
    }
}