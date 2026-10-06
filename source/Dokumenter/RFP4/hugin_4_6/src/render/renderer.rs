use std::sync::Arc;

use eframe::egui;
use eframe::egui_wgpu::{CallbackTrait, CallbackResources, ScreenDescriptor};

use crate::simulation::gpu_field::GpuField;

pub struct Renderer {
    gpu: Arc<GpuField>,
    pipeline: Arc<wgpu::RenderPipeline>,
}

impl Renderer {

    pub fn new(
        device: &wgpu::Device,
        format: wgpu::TextureFormat,
        gpu: Arc<GpuField>,
    ) -> Self {

        let shader = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("node_shader"),
            source: wgpu::ShaderSource::Wgsl(
                include_str!("../simulation/gpu_field.wgsl").into()
            ),
        });

        let layout = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("layout"),
            bind_group_layouts: &[],
            push_constant_ranges: &[],
        });

        let pipeline = device.create_render_pipeline(&wgpu::RenderPipelineDescriptor {
            label: Some("node_pipeline"),
            layout: Some(&layout),

            vertex: wgpu::VertexState {
                module: &shader,
                entry_point: "vs_main",
                buffers: &[wgpu::VertexBufferLayout {
                    array_stride: 16,
                    step_mode: wgpu::VertexStepMode::Instance,
                    attributes: &[
                        wgpu::VertexAttribute {
                            offset: 0,
                            shader_location: 0,
                            format: wgpu::VertexFormat::Float32x2,
                        },
                        wgpu::VertexAttribute {
                            offset: 8,
                            shader_location: 1,
                            format: wgpu::VertexFormat::Float32,
                        },
                    ],
                }],
            },

            fragment: Some(wgpu::FragmentState {
                module: &shader,
                entry_point: "fs_main",
                targets: &[Some(wgpu::ColorTargetState {
                    format,
                    blend: Some(wgpu::BlendState::ALPHA_BLENDING),
                    write_mask: wgpu::ColorWrites::ALL,
                })],
            }),

            primitive: wgpu::PrimitiveState {
                topology: wgpu::PrimitiveTopology::TriangleStrip,
                ..Default::default()
            },

            depth_stencil: None,
            multisample: wgpu::MultisampleState::default(),
            multiview: None,
        });

        Self {
            gpu,
            pipeline: Arc::new(pipeline),
        }
    }

    pub fn paint_callback(
        &self,
        node_count: u32,
    ) -> impl CallbackTrait {

        let gpu = self.gpu.clone();
        let pipeline = self.pipeline.clone();

        struct Callback {
            gpu: Arc<GpuField>,
            pipeline: Arc<wgpu::RenderPipeline>,
            node_count: u32,
        }

        impl CallbackTrait for Callback {

            fn prepare(
                &self,
                _device: &wgpu::Device,
                _queue: &wgpu::Queue,
                _screen_descriptor: &ScreenDescriptor,
                _encoder: &mut wgpu::CommandEncoder,
                _resources: &mut CallbackResources,
            ) -> Vec<wgpu::CommandBuffer> {
                vec![]
            }

            fn paint<'a>(
                &'a self,
                _info: egui::PaintCallbackInfo,
                render_pass: &mut wgpu::RenderPass<'a>,
                _resources: &'a CallbackResources,
            ) {
                render_pass.set_pipeline(&self.pipeline);
                render_pass.set_vertex_buffer(0, self.gpu.buffer.slice(..));

                // 🔥 quad per node
                render_pass.draw(0..4, 0..self.node_count);
            }
        }

        Callback {
            gpu,
            pipeline,
            node_count,
        }
    }
}