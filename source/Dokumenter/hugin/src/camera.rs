//camera.rs

use eframe::egui::{self, Pos2};
use bytemuck::{Pod, Zeroable};
use std::ops::{Add, Sub, Mul, Div};

#[repr(C)]
#[derive(Clone, Copy, Debug, Pod, Zeroable)]
pub struct Vec3 {
    pub x: f32,
    pub y: f32,
    pub z: f32,
}

impl Vec3 {
    pub fn new(x: f32, y: f32, z: f32) -> Self {
        Self { x, y, z }
    }

    pub fn zero() -> Self {
        Self { x: 0.0, y: 0.0, z: 0.0 }
    }

    pub fn sub(self, o: Vec3) -> Vec3 {
        Vec3::new(self.x - o.x, self.y - o.y, self.z - o.z)
    }

    pub fn dist2(self, o: Vec3) -> f32 {
        let dx = self.x - o.x;
        let dy = self.y - o.y;
        let dz = self.z - o.z;
        dx * dx + dy * dy + dz * dz
    }

    pub fn dot(self, o: Vec3) -> f32 {
        self.x * o.x + self.y * o.y + self.z * o.z
    }
}

// Operator overloading for renere fysikk-kode
impl Add for Vec3 {
    type Output = Self;
    fn add(self, other: Self) -> Self {
        Self::new(self.x + other.x, self.y + other.y, self.z + other.z)
    }
}

impl Sub for Vec3 {
    type Output = Self;
    fn sub(self, other: Self) -> Self {
        Self::new(self.x - other.x, self.y - other.y, self.z - other.z)
    }
}

impl Mul<f32> for Vec3 {
    type Output = Self;
    fn mul(self, scalar: f32) -> Self {
        Self::new(self.x * scalar, self.y * scalar, self.z * scalar)
    }
}

impl Div<f32> for Vec3 {
    type Output = Self;
    fn div(self, scalar: f32) -> Self {
        Self::new(self.x / scalar, self.y / scalar, self.z / scalar)
    }
}

pub struct Camera {
    pub pos: Vec3,
    pub yaw: f32,
    pub pitch: f32,
    pub move_speed: f32,
    pub zoom_speed: f32,
}

impl Camera {
    pub fn new() -> Self {
        Self {
            pos: Vec3::new(0.0, 0.0, -1200000.0),
            yaw: 0.0,
            pitch: 0.0,
            move_speed: 1000.0,
            zoom_speed: 1.0,
        }
    }

    fn basis(&self) -> (Vec3, Vec3, Vec3) {
        let (sy, cy) = self.yaw.sin_cos();
        let (sp, cp) = self.pitch.sin_cos();

        let forward = Vec3::new(sy * cp, -sp, cy * cp);
        let right = Vec3::new(cy, 0.0, -sy);
        let up = Vec3::new(sy * sp, cp, cy * sp);

        (forward, right, up)
    }

    pub fn update(&mut self, ctx: &egui::Context) {
        let dt = ctx.input(|i| i.stable_dt);
        let (forward, right, up) = self.basis();

        ctx.input(|i| {
            let speed = if i.modifiers.shift { self.move_speed * 3.0 } else { self.move_speed } * dt;

            if i.key_down(egui::Key::W) { self.pos = self.pos + forward * speed; }
            if i.key_down(egui::Key::S) { self.pos = self.pos - forward * speed; }
            if i.key_down(egui::Key::A) { self.pos = self.pos - right * speed; }
            if i.key_down(egui::Key::D) { self.pos = self.pos + right * speed; }
            if i.key_down(egui::Key::Q) { self.pos = self.pos - up * speed; }
            if i.key_down(egui::Key::E) { self.pos = self.pos + up * speed; }

            if i.pointer.primary_down() {
                let d = i.pointer.delta();
                self.yaw -= d.x * 0.005;
                self.pitch -= d.y * 0.005;
                self.pitch = self.pitch.clamp(-1.5, 1.5);
            }

            let scroll = i.raw_scroll_delta.y;
            if scroll != 0.0 {
                let zoom = scroll * self.zoom_speed;
                self.pos = self.pos + forward * zoom;
            }
        });
    }

    pub fn project(&self, p: Vec3, center: Pos2) -> Option<(Pos2, f32)> {
        let rel = p - self.pos;
        let (forward, right, up) = self.basis();

        let x = rel.dot(right);
        let y = rel.dot(up);
        let z = rel.dot(forward);

        if z <= 5.0 { return None; }

        let scale = 1200.0 / z;

        Some((
            Pos2::new(center.x + x * scale, center.y - y * scale),
            scale
        ))
    }
}