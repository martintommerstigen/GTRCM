use eframe::egui::{self, Pos2};
use bytemuck::{Pod, Zeroable};

#[repr(C)]
#[derive(Copy, Clone, Pod, Zeroable)]
pub struct Vec3 {
    pub x: f32,
    pub y: f32,
    pub z: f32,
}

impl Vec3 {

    pub fn zero() -> Self {
        Self { x:0.0, y:0.0, z:0.0 }
    }

    pub fn length(self) -> f32 {
        (self.x*self.x + self.y*self.y + self.z*self.z).sqrt()
    }

    pub fn normalize(self) -> Vec3 {

        let l = self.length();

        if l == 0.0 {
            return self;
        }

        Vec3 {
            x: self.x / l,
            y: self.y / l,
            z: self.z / l,
        }

    }

    pub fn dot(a: Vec3, b: Vec3) -> f32 {
        a.x*b.x + a.y*b.y + a.z*b.z
    }

    pub fn cross(a: Vec3, b: Vec3) -> Vec3 {

        Vec3 {
            x: a.y*b.z - a.z*b.y,
            y: a.z*b.x - a.x*b.z,
            z: a.x*b.y - a.y*b.x,
        }

    }

    pub fn lerp(self, other: Vec3, t: f32) -> Vec3 {

        Vec3 {
            x: self.x + (other.x - self.x) * t,
            y: self.y + (other.y - self.y) * t,
            z: self.z + (other.z - self.z) * t,
        }

    }

}

impl std::ops::Add for Vec3 {

    type Output = Vec3;

    fn add(self, rhs: Vec3) -> Vec3 {

        Vec3 {
            x: self.x + rhs.x,
            y: self.y + rhs.y,
            z: self.z + rhs.z,
        }

    }

}

pub struct Camera {

    pub pos: Vec3,

    pub yaw: f32,
    pub pitch: f32,

    pub speed: f32,
}

impl Camera {

    pub fn new() -> Self {

        Self {

            pos: Vec3 { x:0.0, y:800.0, z:900.0 },

            yaw: 0.8,
            pitch: -0.6,

            speed: 400.0,
        }

    }

    pub fn update(&mut self, ctx: &egui::Context, dt: f32) {

        ctx.input(|input| {

            let cy = self.yaw.cos();
            let sy = self.yaw.sin();

            let forward = Vec3 {
                x: sy,
                y: 0.0,
                z: cy,
            }.normalize();

            let right = Vec3 {
                x: cy,
                y: 0.0,
                z: -sy,
            }.normalize();

            if input.key_down(egui::Key::W) {
                self.pos.x += forward.x * self.speed * dt;
                self.pos.z += forward.z * self.speed * dt;
            }

            if input.key_down(egui::Key::S) {
                self.pos.x -= forward.x * self.speed * dt;
                self.pos.z -= forward.z * self.speed * dt;
            }

            if input.key_down(egui::Key::A) {
                self.pos.x -= right.x * self.speed * dt;
                self.pos.z -= right.z * self.speed * dt;
            }

            if input.key_down(egui::Key::D) {
                self.pos.x += right.x * self.speed * dt;
                self.pos.z += right.z * self.speed * dt;
            }

            if input.key_down(egui::Key::Space) {
                self.pos.y += self.speed * dt;
            }

            if input.key_down(egui::Key::C) {
                self.pos.y -= self.speed * dt;
            }

            // scroll zoom
            let scroll = input.raw_scroll_delta.y;

            if scroll.abs() > 0.0 {

                let cy = self.yaw.cos();
                let sy = self.yaw.sin();
                let cp = self.pitch.cos();
                let sp = self.pitch.sin();

                let forward = Vec3 {
                    x: sy * cp,
                    y: sp,
                    z: cy * cp,
                }.normalize();

                let zoom_speed = self.speed * 0.25;

                self.pos.x += forward.x * scroll * zoom_speed * dt;
                self.pos.y += forward.y * scroll * zoom_speed * dt;
                self.pos.z += forward.z * scroll * zoom_speed * dt;
            }

            if input.pointer.primary_down() {

                let delta = input.pointer.delta();

                self.yaw += delta.x * 0.004;
                self.pitch -= delta.y * 0.004;

                self.pitch = self.pitch.clamp(-1.4, 1.4);
            }

        });
    }



    pub fn world_to_screen(&self, pos: Vec3, center: Pos2) -> Pos2 {

    let rel = Vec3 {
        x: pos.x - self.pos.x,
        y: pos.y - self.pos.y,
        z: pos.z - self.pos.z,
    };

    let cy = self.yaw.cos();
    let sy = self.yaw.sin();
    let cp = self.pitch.cos();
    let sp = self.pitch.sin();

    // kameraets fremover
    let forward = Vec3 {
        x: sy * cp,
        y: sp,
        z: cy * cp,
    }.normalize();

    // verdens opp
    let world_up = Vec3 { x:0.0, y:1.0, z:0.0 };

    // bygg ortonormal basis
    let right = Vec3::cross(world_up, forward).normalize();
    let up    = Vec3::cross(forward, right).normalize();

    // projeksjon
    let x = Vec3::dot(rel, right);
    let y = Vec3::dot(rel, up);
    let mut z = Vec3::dot(rel, forward);

    if z < 0.1 {
        z = 0.1;
    }

    let f = 700.0 / z;

    Pos2 {
        x: center.x + x * f,
        y: center.y - y * f,
    }
}

}