use eframe::egui::Pos2;

#[derive(Clone, Copy, PartialEq, bytemuck::Pod, bytemuck::Zeroable)]
#[repr(C)]
pub struct Vec3 { pub x: f32, pub y: f32, pub z: f32 }

impl Vec3 {
    pub fn zero() -> Self { Self { x: 0.0, y: 0.0, z: 0.0 } }
    
    pub fn dist(&self, other: &Vec3) -> f32 {
        ((self.x - other.x).powi(2) + (self.y - other.y).powi(2) + (self.z - other.z).powi(2)).sqrt()
    }

    pub fn dot(&self, other: &Vec3) -> f32 {
        self.x * other.x + self.y * other.y + self.z * other.z
    }

    pub fn lerp(self, other: Self, t: f32) -> Self {
        Self {
            x: self.x + (other.x - self.x) * t,
            y: self.y + (other.y - self.y) * t,
            z: self.z + (other.z - self.z) * t,
        }
    }
}

impl std::ops::Add<Vec3> for Vec3 {
    type Output = Vec3;
    fn add(self, rhs: Vec3) -> Vec3 {
        Vec3 { x: self.x + rhs.x, y: self.y + rhs.y, z: self.z + rhs.z }
    }
}

impl std::ops::Sub<Vec3> for Vec3 {
    type Output = Vec3;
    fn sub(self, rhs: Vec3) -> Vec3 {
        Vec3 { x: self.x - rhs.x, y: self.y - rhs.y, z: self.z - rhs.z }
    }
}

impl std::ops::Mul<f32> for Vec3 {
    type Output = Vec3;
    fn mul(self, rhs: f32) -> Vec3 {
        Vec3 { x: self.x * rhs, y: self.y * rhs, z: self.z * rhs }
    }
}

pub struct Camera {
    pub pos: Vec3,
    pub yaw: f32,
    pub pitch: f32,
}

impl Camera {
    pub fn new() -> Self {
        Self {
            pos: Vec3 { x: 0.0, y: 0.0, z: 1200.0 },
            yaw: -1.5708,
            pitch: 0.0,
        }
    }

    pub fn get_basis(&self) -> (Vec3, Vec3, Vec3) {
        let (sy, cy) = self.yaw.sin_cos();
        let (sp, cp) = self.pitch.sin_cos();
        let f = Vec3 { x: cy * cp, y: sp, z: sy * cp };
        let r = Vec3 { x: -sy, y: 0.0, z: cy };
        let u = Vec3 {
            x: r.y * f.z - r.z * f.y,
            y: r.z * f.x - r.x * f.z,
            z: r.x * f.y - r.y * f.x,
        };
        (f, r, u)
    }

    pub fn project(&self, world: Vec3, screen_center: Pos2) -> Option<(Pos2, f32)> {
        let (f, r, u) = self.get_basis();
        let v = world - self.pos;
        let depth = v.dot(&f);
        if depth < 0.1 { return None; }

        let scale = 1000.0 / depth;
        let x_off = v.dot(&r) * scale;
        let y_off = v.dot(&u) * scale;

        Some((Pos2::new(screen_center.x + x_off, screen_center.y - y_off), scale))
    }
}