//gpu_field.rs

use wgpu::util::DeviceExt;

pub struct GpuField {

    pub entity_buffer: wgpu::Buffer,
    pub force_buffer: wgpu::Buffer,
    pub screen_buffer: wgpu::Buffer,
    pub link_buffer: wgpu::Buffer,
    pub camera_buffer: wgpu::Buffer,
    pub link_count_buffer: wgpu::Buffer,

    pipeline: wgpu::ComputePipeline,
    bind_group: wgpu::BindGroup,

    capacity: usize,
}

impl GpuField {

    pub fn new(
        device: &wgpu::Device,
        capacity: usize,
        shader: &wgpu::ShaderModule
    ) -> Self {

        let entity_buffer = device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("entities"),
            size: (capacity * 48) as u64,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });

        let force_buffer = device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("forces"),
            size: (capacity * 16) as u64,
            usage: wgpu::BufferUsages::STORAGE,
            mapped_at_creation: false,
        });

        let screen_buffer = device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("screen_nodes"),
            size: (capacity * 16) as u64,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::VERTEX,
            mapped_at_creation: false,
        });

       const MAX_LINKS: usize = 100000;

let link_buffer = device.create_buffer(&wgpu::BufferDescriptor {
    label: Some("links"),
    size: (MAX_LINKS * 48) as u64,
    usage: wgpu::BufferUsages::STORAGE,
    mapped_at_creation: false,
});

        let camera_buffer = device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("camera"),
            size: 64,
            usage: wgpu::BufferUsages::UNIFORM | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });

        let link_count_buffer = device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("link_counter"),
            size: 4,
            usage: wgpu::BufferUsages::STORAGE | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });

        let layout =
            device.create_bind_group_layout(&wgpu::BindGroupLayoutDescriptor {
                label: Some("gpu_field_layout"),
                entries: &[
                    buffer_layout(0),
                    buffer_layout(1),
                    buffer_layout(2),
                    buffer_layout(3),
                    uniform_layout(4),
                    buffer_layout(5),
                ],
            });

        let pipeline_layout =
            device.create_pipeline_layout(&wgpu::PipelineLayoutDescriptor {
                label: Some("gpu_field_pipeline_layout"),
                bind_group_layouts: &[&layout],
                push_constant_ranges: &[],
            });

        let pipeline =
            device.create_compute_pipeline(&wgpu::ComputePipelineDescriptor {
                label: Some("gpu_field_pipeline"),
                layout: Some(&pipeline_layout),
                module: shader,
                entry_point: "project_nodes",
            });

        let bind_group =
            device.create_bind_group(&wgpu::BindGroupDescriptor {
                label: Some("gpu_field_bind_group"),
                layout: &layout,
                entries: &[
                    entry(0, &entity_buffer),
                    entry(1, &force_buffer),
                    entry(2, &screen_buffer),
                    entry(3, &link_buffer),
                    entry(4, &camera_buffer),
                    entry(5, &link_count_buffer),
                ],
            });

        Self {
            entity_buffer,
            force_buffer,
            screen_buffer,
            link_buffer,
            camera_buffer,
            link_count_buffer,
            pipeline,
            bind_group,
            capacity,
        }
    }

    pub fn dispatch(&self, encoder: &mut wgpu::CommandEncoder, count: u32) {

        let mut pass =
            encoder.begin_compute_pass(&wgpu::ComputePassDescriptor {
                label: Some("gpu_compute"),
                timestamp_writes: None,
            });

        pass.set_pipeline(&self.pipeline);
        pass.set_bind_group(0, &self.bind_group, &[]);

        let groups = (count + 63) / 64;

        pass.dispatch_workgroups(groups, 1, 1);
    }
}

fn buffer_layout(binding: u32) -> wgpu::BindGroupLayoutEntry {
    wgpu::BindGroupLayoutEntry {
        binding,
        visibility: wgpu::ShaderStages::COMPUTE,
        ty: wgpu::BindingType::Buffer {
            ty: wgpu::BufferBindingType::Storage { read_only: false },
            has_dynamic_offset: false,
            min_binding_size: None,
        },
        count: None,
    }
}

fn uniform_layout(binding: u32) -> wgpu::BindGroupLayoutEntry {
    wgpu::BindGroupLayoutEntry {
        binding,
        visibility: wgpu::ShaderStages::COMPUTE,
        ty: wgpu::BindingType::Buffer {
            ty: wgpu::BufferBindingType::Uniform,
            has_dynamic_offset: false,
            min_binding_size: None,
        },
        count: None,
    }
}

fn entry(binding: u32, buffer: &wgpu::Buffer) -> wgpu::BindGroupEntry<'_> {
    wgpu::BindGroupEntry {
        binding,
        resource: buffer.as_entire_binding(),
    }
}