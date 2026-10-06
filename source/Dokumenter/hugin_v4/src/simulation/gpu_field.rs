//use std::sync::Arc;
use bytemuck::{Pod, Zeroable};
use wgpu::util::DeviceExt;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
pub struct GpuInput {
    pub target_pos: [f32; 4],
    pub params: [f32; 4], // mass, coherence, tension, energy
}

pub struct GpuField {
    pub capacity: usize,
    
    // Buffers
    pub entity_buffer: wgpu::Buffer,
    pub input_buffer: wgpu::Buffer,
    pub force_buffer: wgpu::Buffer,
    pub screen_buffer: wgpu::Buffer,
    pub link_buffer: wgpu::Buffer,
    pub camera_buffer: wgpu::Buffer,
    pub indirect_buffer: wgpu::Buffer,

    // Bind Groups
    pub compute_bind_group: wgpu::BindGroup,
    pub render_bind_group: wgpu::BindGroup,

    // Pipelines
    pipeline_forces: wgpu::ComputePipeline,
    pipeline_integrate: wgpu::ComputePipeline,
    pipeline_web: wgpu::ComputePipeline,
    pipeline_project: wgpu::ComputePipeline,
    pub render_pipeline: wgpu::RenderPipeline,
    pub render_web_pipeline: wgpu::RenderPipeline,
}

impl GpuField {
    pub fn new(device: &wgpu::Device, _queue: &wgpu::Queue, format: wgpu::TextureFormat) -> Self {
        let capacity = 5000;
        let max_links = 250_000;

        // --- BUFFERS ---
        let entity_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("entities"), size: (capacity * 64) as u64, usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false });
        let input_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("inputs"), size: (capacity * 32) as u64, usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false });
        let force_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("forces"), size: (capacity * 16) as u64, usage: wgpu::BufferUsages::STORAGE, mapped_at_creation: false });
        let screen_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("screen_nodes"), size: (capacity * 16) as u64, usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::VERTEX, mapped_at_creation: false });
        let link_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("links"), size: (max_links * 48) as u64, usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::VERTEX, mapped_at_creation: false });
        let camera_buffer = device.create_buffer(&wgpu::BufferDescriptor { label: Some("camera"), size: 80, usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST, mapped_at_creation: false });
        
        let indirect_buffer = device.create_buffer_init(&wgpu::util::BufferInitDescriptor { 
            label: Some("indirect"), 
            contents: bytemuck::cast_slice(&[2u32, 0, 0, 0]), 
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::INDIRECT | wgpu::BufferUsages::COPY_DST 
        });

        // --- SHADER ---
        let shader = device.create_shader_module(wgpu::ShaderModuleDescriptor {
            label: Some("gpu_field_shader"),
            source: wgpu::ShaderSource::Wgsl(include_str!("gpu_field.wgsl").into()),
        });

        // --- BIND GROUPS ---
        let compute_layout = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("compute_layout"),
            entries: &[
                wgpu::BindGroupLayoutEntry { binding: 0, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Storage { read_only: false }, has_dynamic_offset: false, min_binding_size: None }, count: None },
                wgpu::BindGroupLayoutEntry { binding: 1, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Storage { read_only: true }, has_dynamic_offset: false, min_binding_size: None }, count: None },
                wgpu::BindGroupLayoutEntry { binding: 2, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Storage { read_only: false }, has_dynamic_offset: false, min_binding_size: None }, count: None },
                wgpu::BindGroupLayoutEntry { binding: 3, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Storage { read_only: false }, has_dynamic_offset: false, min_binding_size: None }, count: None },
                wgpu::BindGroupLayoutEntry { binding: 4, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Storage { read_only: false }, has_dynamic_offset: false, min_binding_size: None }, count: None },
                wgpu::BindGroupLayoutEntry { binding: 5, visibility: wgpu::ShaderStages::COMPUTE | wgpu::ShaderStages::VERTEX, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Uniform, has_dynamic_offset: false, min_binding_size: None }, count: None },
                wgpu::BindGroupLayoutEntry { binding: 6, visibility: wgpu::ShaderStages::COMPUTE, ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Storage { read_only: false }, has_dynamic_offset: false, min_binding_size: None }, count: None },
            ],
        });

        let compute_bind_group = device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("compute_bind_group"),
            layout: &compute_layout,
            entries: &[
                wgpu::BindGroupEntry { binding: 0, resource: entity_buffer.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 1, resource: input_buffer.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 2, resource: force_buffer.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 3, resource: screen_buffer.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 4, resource: link_buffer.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 5, resource: camera_buffer.as_entire_binding() },
                wgpu::BindGroupEntry { binding: 6, resource: indirect_buffer.as_entire_binding() },
            ],
        });

        let render_layout = device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
            label: Some("render_layout"),
            entries: &[ wgpu::BindGroupLayoutEntry { 
                binding: 5, // <--- FIKSEN: Vi må matche @binding(5) fra WGSL! (Dette var 0)
                visibility: wgpu::ShaderStages::VERTEX, 
                ty: wgpu::BindingType::Buffer { ty: wgpu::BufferBindingType::Uniform, has_dynamic_offset: false, min_binding_size: None }, 
                count: None 
            } ],
        });
        
        let render_bind_group = device.create_bind_group(&wgpu::BindGroupDescriptor {
            label: Some("render_bind_group"), layout: &render_layout,
            entries: &[ wgpu::BindGroupEntry { 
                binding: 5, // <--- FIKSEN: Samme her!
                resource: camera_buffer.as_entire_binding() 
            } ],
        });

        // --- PIPELINES ---
        let compute_pipeline_layout = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor { label: None, bind_group_layouts: &[&compute_layout], push_constant_ranges: &[] });
        let pipeline_forces = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("forces"), layout: Some(&compute_pipeline_layout), module: &shader, entry_point: "compute_forces" });
        let pipeline_integrate = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("integrate"), layout: Some(&compute_pipeline_layout), module: &shader, entry_point: "integrate" });
        let pipeline_web = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("web"), layout: Some(&compute_pipeline_layout), module: &shader, entry_point: "build_web" });
        let pipeline_project = device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor { label: Some("project"), layout: Some(&compute_pipeline_layout), module: &shader, entry_point: "project_nodes" });

        let star_layout = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor { label: None, bind_group_layouts: &[&render_layout], push_constant_ranges: &[] });
        let render_pipeline = device.create_render_pipeline(&wgpu::RenderPipelineDescriptor {
            label: Some("render_nodes"), layout: Some(&star_layout),
            vertex: wgpu::VertexState {
                module: &shader, entry_point: "vs_main",
                buffers: &[wgpu::VertexBufferLayout {
                    array_stride: 16, step_mode: wgpu::VertexStepMode::Instance,
                    attributes: &[
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32x2, offset: 0, shader_location: 0 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32, offset: 8, shader_location: 1 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32, offset: 12, shader_location: 2 },
                    ],
                }],
            },
            fragment: Some(wgpu::FragmentState { module: &shader, entry_point: "fs_main", targets: &[Some(wgpu::ColorTargetState { format, blend: Some(wgpu::BlendState::ALPHA_BLENDING), write_mask: wgpu::ColorWrites::ALL })] }),
            primitive: wgpu::PrimitiveState { topology: wgpu::PrimitiveTopology::TriangleStrip, ..Default::default() },
            depth_stencil: None, multisample: wgpu::MultisampleState::default(), multiview: None,
        });

        let web_layout = device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor { label: None, bind_group_layouts: &[&render_layout], push_constant_ranges: &[] });
        let render_web_pipeline = device.create_render_pipeline(&wgpu::RenderPipelineDescriptor {
            label: Some("render_web"), layout: Some(&web_layout),
            vertex: wgpu::VertexState {
                module: &shader, entry_point: "vs_line_main",
                buffers: &[wgpu::VertexBufferLayout {
                    array_stride: 48, step_mode: wgpu::VertexStepMode::Instance,
                    attributes: &[
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32x4, offset: 0, shader_location: 3 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32x4, offset: 16, shader_location: 4 },
                        wgpu::VertexAttribute { format: wgpu::VertexFormat::Float32, offset: 32, shader_location: 5 },
                    ],
                }],
            },
            fragment: Some(wgpu::FragmentState { module: &shader, entry_point: "fs_line_main", targets: &[Some(wgpu::ColorTargetState { format, blend: Some(wgpu::BlendState::ALPHA_BLENDING), write_mask: wgpu::ColorWrites::ALL })] }),
            primitive: wgpu::PrimitiveState { topology: wgpu::PrimitiveTopology::LineList, ..Default::default() },
            depth_stencil: None, multisample: wgpu::MultisampleState::default(), multiview: None,
        });

        Self {
            capacity,
            entity_buffer, input_buffer, force_buffer, screen_buffer, link_buffer, camera_buffer, indirect_buffer,
            compute_bind_group, render_bind_group,
            pipeline_forces, pipeline_integrate, pipeline_web, pipeline_project,
            render_pipeline, render_web_pipeline,
        }
    }

   pub fn update_nodes(&self, queue: &wgpu::Queue, nodes: &[crate::perception::engine::PerceivedNode]) {
        // Vi allokerer alltid FULL kapasitet for å overskrive og drepe gamle spøkelses-noder!
        let mut gpu_inputs = vec![GpuInput { target_pos: [0.0; 4], params: [0.0; 4] }; self.capacity];
        
        for n in nodes.iter() {
            // FIKS: Bruk nodens permanente gpu_index i stedet for loop-enumeratoren!
            if n.gpu_index < self.capacity {
                let mass = (n.coherence * n.energy).max(0.01);
                gpu_inputs[n.gpu_index] = GpuInput {
                    target_pos: [n.estimated_pos[0], n.estimated_pos[1], n.estimated_pos[2], 0.0],
                    params: [mass, n.coherence, n.tension, n.energy],
                };
            }
        }

        queue.write_buffer(&self.input_buffer, 0, bytemuck::cast_slice(&gpu_inputs));
    }

    pub fn dispatch(&self, encoder: &mut wgpu::CommandEncoder, count: u32) {
        encoder.clear_buffer(&self.indirect_buffer, 4, Some(4)); // Tøm Draw Count

        let mut pass = encoder.begin_compute_pass(&wgpu::ComputePassDescriptor { label: None, timestamp_writes: None });
        pass.set_bind_group(0, &self.compute_bind_group, &[]);
        let groups = (count + 63) / 64;

        if groups > 0 {
            pass.set_pipeline(&self.pipeline_forces); pass.dispatch_workgroups(groups, 1, 1);
            pass.set_pipeline(&self.pipeline_integrate); pass.dispatch_workgroups(groups, 1, 1);
            pass.set_pipeline(&self.pipeline_web); pass.dispatch_workgroups(groups, 1, 1);
            pass.set_pipeline(&self.pipeline_project); pass.dispatch_workgroups(groups, 1, 1);
        }
    }
}