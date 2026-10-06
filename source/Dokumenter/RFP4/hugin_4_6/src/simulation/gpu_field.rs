use std::sync::Arc;

#[repr(C)]
#[derive(Clone, Copy, bytemuck::Pod, bytemuck::Zeroable)]
pub struct GpuInput {
    pub pos: [f32; 2],
    pub energy: f32,
    pub _pad: f32,
}

pub struct GpuField {
    pub capacity: usize,
    pub buffer: wgpu::Buffer,
    pub queue: Arc<wgpu::Queue>,
}

impl GpuField {

    pub fn new(
        device: &wgpu::Device,
        queue: Arc<wgpu::Queue>,
    ) -> Self {

        let capacity = 100_000;

        let buffer = device.create_buffer(&wgpu::BufferDescriptor {
            label: Some("gpu_input_buffer"),
            size: (capacity * std::mem::size_of::<GpuInput>()) as u64,
            usage: wgpu::BufferUsages::VERTEX | wgpu::BufferUsages::COPY_DST,
            mapped_at_creation: false,
        });

        Self {
            capacity,
            buffer,
            queue,
        }
    }

    pub fn update_nodes(
        &self,
        nodes: &[crate::perception::engine::VisibleNode],
    ) {

        let count = nodes.len().min(self.capacity);

        let mut data = Vec::with_capacity(count);

        // 🔥 viktig: dynamisk scale
        let scale = 2000.0;

        for n in nodes.iter().take(count) {

            let x = (n.pos[0] / scale).clamp(-1.0, 1.0);
            let y = (n.pos[1] / scale).clamp(-1.0, 1.0);

            data.push(GpuInput {
                pos: [x, y],
                energy: n.energy,
                _pad: 0.0,
            });
        }

        // 🔥 DEBUG (kun første node)
        if let Some(first) = data.first() {
            println!("GPU first: {:?}", first.pos);
        }

        self.queue.write_buffer(
            &self.buffer,
            0,
            bytemuck::cast_slice(&data),
        );
    }
}