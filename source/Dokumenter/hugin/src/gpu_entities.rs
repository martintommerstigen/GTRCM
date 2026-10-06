//gpu_entities.rs

use bytemuck::{Pod, Zeroable};
use crate::camera::Vec3;

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
pub struct GpuEntity {
    pub pos: Vec3,
    pub coherence: f32,
    pub energy: f32,
    pub _pad: [f32;3],
}

#[repr(C)]
#[derive(Clone, Copy, Pod, Zeroable)]
pub struct ScreenNode {
    pub pos: [f32;2],
    pub scale: f32,
    pub coherence: f32,
}