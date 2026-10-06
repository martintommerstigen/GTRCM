// src/gpu_field.rs

#[allow(dead_code)]
pub struct GpuField {
    pub entity_buffer: wgpu::Buffer,
    pub force_buffer: wgpu::Buffer,
    pub screen_buffer: wgpu::Buffer,
    pub link_buffer: wgpu::Buffer,
    pub camera_buffer: wgpu::Buffer,
    pub indirect_buffer: wgpu::Buffer,

    pipeline_forces: wgpu::ComputePipeline,
    pipeline_integrate: wgpu::ComputePipeline,
    pipeline_web: wgpu::ComputePipeline,
    pipeline_project: wgpu::ComputePipeline,
    
    pub render_pipeline: wgpu::RenderPipeline,
    pub render_web_pipeline: wgpu::RenderPipeline,

    compute_bind_group: wgpu::BindGroup,
    pub render_bind_group: wgpu::BindGroup,
    pub capacity: usize,
}

impl GpuField {
    pub fn new(
        device: &wgpu::Device,
        capacity: usize,
        shader: &wgpu::ShaderModule,
        target_format: wgpu::TextureFormat,
    ) -> Self {
        use wgpu::util::DeviceExt;

        let entity_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("entities"), size: (capacity * 64) as u64, usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false });
        let force_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("forces"), size: (capacity * 16) as u64, usage: wgpu::BufferUsages::STORAGE, mapped_at_creation: false });
        let screen_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("screen_nodes"), size: (capacity * 16) as u64, usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::VERTEX, mapped_at_creation: false });
        
        // Kapasitet for 250 000 linker
        const MAX_LINKS: usize = 250000;
        let link_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("links"), size: (MAX_LINKS * 48) as u64, usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::VERTEX | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false });
        
        let camera_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("camera"), size: 64, usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false });
        
        let indirect_buffer = device.create_buffer_init(&wgpu::util::BufferInitDescriptor {
            label: Some("indirect_draw_buffer"),
            contents: bytemuck::cast_slice(&[2u32, 0, 0, 0]),
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_DST | wgpu::BufferUsages::INDIRECT,
        });

        let compute_layout = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("compute_layout"),
            entries: &[
                buffer_layout(0), buffer_layout(1), buffer_layout(2),
                buffer_layout(3), uniform_layout(4), buffer_layout(5),
            ],
        });

        let render_layout = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("render_layout"),
            entries: &[
                wgpu::BindGroupLayoutEntry {
                    binding: 0,
                    visibility: wgpu::ShaderStages::VERTEX,
                    ty: wgpu::BindingType::Buffer {
                        ty: wgpu::BufferBindingType::Uniform,
                        has_dynamic_offset: false,
                        min_binding_size: None,
                    },
                    count: None,
                }
            ],
        });

        let compute_pipeline_layout = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("compute_pipeline_layout"),
            bind_group_layouts: &[&compute_layout],
            push_constant_ranges: &[],
        });

        let pipeline_forces = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("forces"), layout: Some(&compute_pipeline_layout), module: shader, entry_point: "compute_forces" });
        let pipeline_integrate = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("integrate"), layout: Some(&compute_pipeline_layout), module: shader, entry_point: "integrate" });
        let pipeline_web = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("web"), layout: Some(&compute_pipeline_layout), module: shader, entry_point: "build_web" });
        let pipeline_project = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("project"), layout: Some(&compute_pipeline_layout), module: shader, entry_point: "project_nodes" });

        let star_pipeline_layout = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor { 
            label: Some("star_pipeline_layout"), 
            bind_group_layouts: &[&render_layout], 
            push_constant_ranges: &[] 
        });
        
        let render_pipeline = device.create_render_pipeline(&wgpu::RenderPipelineDescriptor {
            label: Some("render_nodes"),
            layout: Some(&star_pipeline_layout),
            vertex: wgpu::VertexState {
                module: shader, entry_point: "vs_main",
                buffers: &[wgpu::VertexBufferLayout {
                    array_stride: 16, step_mode: wgpu::VertexStepMode::Instance,
                    attributes: &[
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32x2, offset: 0, shader_location: 0 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32, offset: 8, shader_location: 1 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32, offset: 12, shader_location: 2 },
                    ],
                }],
            },
            fragment: Some(wgpu::FragmentState {
                module: shader, entry_point: "fs_main",
                targets: &[Some(wgpu::ColorTargetState { format: target_format, blend: Some(wgpu::BlendState::ALPHA_BLENDING), write_mask: wgpu::ColorWrites::ALL })],
            }),
            primitive: wgpu::PrimitiveState { topology: wgpu::PrimitiveTopology::TriangleStrip, ..Default::default() },
            depth_stencil: None, multisample: wgpu::MultisampleState::default(), multiview: None,
        });

        let web_pipeline_layout = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
            label: Some("web_render_layout"),
            bind_group_layouts: &[&render_layout],
            push_constant_ranges: &[],
        });
        
        let render_web_pipeline = device.create_render_pipeline(&wgpu::RenderPipelineDescriptor {
            label: Some("render_web"),
            layout: Some(&web_pipeline_layout),
            vertex: wgpu::VertexState {
                module: shader, entry_point: "vs_line_main",
                buffers: &[wgpu::VertexBufferLayout {
                    array_stride: 48, step_mode: wgpu::VertexStepMode::Instance,
                    attributes: &[
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32x4, offset: 0, shader_location: 3 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32x4, offset: 16, shader_location: 4 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32, offset: 32, shader_location: 5 },
                    ],
                }],
            },
            fragment: Some(wgpu::FragmentState {
                module: shader, entry_point: "fs_line_main",
                targets: &[Some(wgpu::ColorTargetState { format: target_format, blend: Some(wgpu::BlendState::ALPHA_BLENDING), write_mask: wgpu::ColorWrites::ALL })],
            }),
            primitive: wgpu::PrimitiveState { topology: wgpu::PrimitiveTopology::LineList, ..Default::default() },
            depth_stencil: None, multisample: wgpu::MultisampleState::default(), multiview: None,
        });

        let compute_bind_group = device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("compute_bind_group"), layout: &compute_layout,
            entries: &[
                entry(0, &entity_buffer), entry(1, &force_buffer), entry(2, &screen_buffer),
                entry(3, &link_buffer), entry(4, &camera_buffer), entry(5, &indirect_buffer),
            ],
        });

        let render_bind_group = device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("render_bind_group"), layout: &render_layout,
            entries: &[entry(0, &camera_buffer)],
        });

        Self {
            entity_buffer, force_buffer, screen_buffer, link_buffer, camera_buffer, indirect_buffer,
            pipeline_forces, pipeline_integrate, pipeline_web, pipeline_project, render_pipeline, render_web_pipeline,
            compute_bind_group, render_bind_group, capacity,
        }
    }

    pub fn dispatch(&self, encoder: &mut wgpu::CommandEncoder, count: u32) {
        encoder.clear_buffer(&self.indirect_buffer, 4, Some(4));
        
        // THE GHOST BUSTER: Fjerner alt gammelt rusk fra linjebufferet
        encoder.clear_buffer(&self.link_buffer, 0, None);
        
        let mut pass = encoder.begin_compute_pass(&wgpu::ComputePassDescriptor { label: Some("gpu_compute_pass"), timestamp_writes: None });
        pass.set_bind_group(0, &self.compute_bind_group, &[]);
        let groups = (count + 63) / 64;
        
        pass.set_pipeline(&self.pipeline_forces); pass.dispatch_workgroups(groups, 1, 1);
        pass.set_pipeline(&self.pipeline_integrate); pass.dispatch_workgroups(groups, 1, 1);
        pass.set_pipeline(&self.pipeline_web); pass.dispatch_workgroups(groups, 1, 1);
        pass.set_pipeline(&self.pipeline_project); pass.dispatch_workgroups(groups, 1, 1);
    }

    pub fn render<'a>(&'a self, render_pass: &mut wgpu::RenderPass<'a>, count: u32) {
        render_pass.set_bind_group(0, &self.render_bind_group, &[]);

        render_pass.set_pipeline(&self.render_web_pipeline);
        render_pass.set_vertex_buffer(0, self.link_buffer.slice(..));
        render_pass.draw_indirect(&self.indirect_buffer, 0);

        render_pass.set_pipeline(&self.render_pipeline);
        render_pass.set_vertex_buffer(0, self.screen_buffer.slice(..));
        render_pass.draw(0..4, 0..count);
    }
}

fn buffer_layout(binding: u32) -> wgpu::BindGroupLayoutEntry { wgpu::BindGroupLayoutEntry { binding, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Storage { read_only: false }, has_dynamic_offset: false, min_binding_size: None }, count: None } }
fn uniform_layout(binding: u32) -> wgpu::BindGroupLayoutEntry { wgpu::BindGroupLayoutEntry { binding, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Uniform, has_dynamic_offset: false, min_binding_size: None }, count: None } }
fn entry(binding: u32, buffer: &wgpu::Buffer) -> wgpu::BindGroupEntry<'_> { wgpu::BindGroupEntry { binding, resource: buffer.as_entire_binding() } }