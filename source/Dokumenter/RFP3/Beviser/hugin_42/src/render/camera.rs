use eframe::egui;

#[repr(C)]
#[derive(Copy, Clone, Debug, bytemuck::Pod, bytemuck::Zeroable)]
pub struct CameraUniform {
    pub pos: [f32; 4],
    pub forward: [f32; 4],
    pub right: [f32; 4],
    pub up: [f32; 4],
    pub time_data: [f32; 4], // x = time
}

pub struct Camera {
    pub pos: [f32; 3],
    pub yaw: f32,
    pub pitch: f32,
}

impl Camera {
    pub fn new() -> Self {
        Self { pos: [0.0, 0.0, -2500.0], yaw: 0.0, pitch: 0.0 }
    }

    pub fn update(&mut self, ctx: &egui::Context) {
        let dt = ctx.input(|i| i.stable_dt).min(0.1);
        ctx.input(|i| {
            let speed = if i.modifiers.shift { 4000.0 } else { 1000.0 } * dt;
            let (sy, cy) = self.yaw.sin_cos();
            let (sp, cp) = self.pitch.sin_cos();

            let forward = [sy * cp, -sp, cy * cp];
            let right = [cy, 0.0, -sy];
            let up = [sy * sp, cp, cy * sp];

            if i.key_down(egui::Key::W) { self.pos[0] += forward[0] * speed; self.pos[1] += forward[1] * speed; self.pos[2] += forward[2] * speed; }
            if i.key_down(egui::Key::S) { self.pos[0] -= forward[0] * speed; self.pos[1] -= forward[1] * speed; self.pos[2] -= forward[2] * speed; }
            if i.key_down(egui::Key::D) { self.pos[0] += right[0] * speed; self.pos[1] += right[1] * speed; self.pos[2] += right[2] * speed; }
            if i.key_down(egui::Key::A) { self.pos[0] -= right[0] * speed; self.pos[1] -= right[1] * speed; self.pos[2] -= right[2] * speed; }
            if i.key_down(egui::Key::E) { self.pos[0] += up[0] * speed; self.pos[1] += up[1] * speed; self.pos[2] += up[2] * speed; }
            if i.key_down(egui::Key::Q) { self.pos[0] -= up[0] * speed; self.pos[1] -= up[1] * speed; self.pos[2] -= up[2] * speed; }

            if i.pointer.secondary_down() {
                let delta = i.pointer.delta();
                self.yaw -= delta.x * 0.003;
                self.pitch -= delta.y * 0.003;
                self.pitch = self.pitch.clamp(-1.5, 1.5);
            }
        });
    }

    pub fn get_uniform(&self, time: f32) -> CameraUniform {
        let (sy, cy) = self.yaw.sin_cos();
        let (sp, cp) = self.pitch.sin_cos();
        CameraUniform {
            pos: [self.pos[0], self.pos[1], self.pos[2], 0.0],
            forward: [sy * cp, -sp, cy * cp, 0.0],
            right: [cy, 0.0, -sy, 0.0],
            up: [sy * sp, cp, cy * sp, 0.0],
            time_data: [time, 0.0, 0.0, 0.0],
        }
    }
}