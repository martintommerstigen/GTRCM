use std::sync::Arc;
use eframe::egui;
use eframe::egui_wgpu::{CallbackTrait, CallbackResources, ScreenDescriptor};
use crate::simulation::gpu_field::GpuField;

#[derive(Clone)]
pub struct Renderer {
    pub gpu: Arc<GpuField>,
}

impl Renderer {
    pub fn new(gpu: Arc<GpuField>) -> Self {
        Self { gpu }
    }

    pub fn paint_callback(
        &self, 
        node_count: u32, 
        show_nodes: bool, 
        show_web: bool
    ) -> RenderCallback {
        RenderCallback {
            gpu: self.gpu.clone(),
            node_count,
            show_nodes,
            show_web,
        }
    }
}

pub struct RenderCallback {
    gpu: Arc<GpuField>,
    node_count: u32,
    show_nodes: bool,
    show_web: bool,
}

impl CallbackTrait for RenderCallback {
    fn prepare(
        &self,
        device: &wgpu::Device,
        _queue: &wgpu::Queue,
        _screen: &ScreenDescriptor,
        _encoder: &mut wgpu::CommandEncoder,
        _resources: &mut CallbackResources,
    ) -> Vec<wgpu::CommandBuffer> {
        let mut encoder = device.create_command_encoder(&wgpu::CommandEncoderDescriptor { label: Some("gpu_compute") });
        self.gpu.dispatch(&mut encoder, self.node_count);
        vec![encoder.finish()]
    }

    fn paint<'a>(
        &'a self,
        _info: egui::PaintCallbackInfo,
        render_pass: &mut wgpu::RenderPass<'a>,
        _resources: &'a CallbackResources,
    ) {
        if self.node_count == 0 { return; }

        if self.show_web {
            render_pass.set_pipeline(&self.gpu.render_web_pipeline);
            render_pass.set_bind_group(0, &self.gpu.render_bind_group, &[]);
            render_pass.set_vertex_buffer(0, self.gpu.link_buffer.slice(..));
            render_pass.draw_indirect(&self.gpu.indirect_buffer, 0);
        }

        if self.show_nodes {
            render_pass.set_pipeline(&self.gpu.render_pipeline);
            render_pass.set_bind_group(0, &self.gpu.render_bind_group, &[]);
            render_pass.set_vertex_buffer(0, self.gpu.screen_buffer.slice(..));
            render_pass.draw(0..4, 0..self.node_count);
        }
    }
}