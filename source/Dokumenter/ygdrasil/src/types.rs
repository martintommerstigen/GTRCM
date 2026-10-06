//types.rs

use serde::{Deserialize, Serialize};
use std::ops::{Add, Mul};
use uuid::Uuid;

#[derive(Clone, Copy, Debug, Serialize, Deserialize)]
pub struct Vec3 {
    pub x: f32,
    pub y: f32,
    pub z: f32,
}

impl Vec3 {
    pub fn new(x: f32, y: f32, z: f32) -> Self { Self { x, y, z } }
    pub fn zero() -> Self { Self { x: 0.0, y: 0.0, z: 0.0 } }
}

impl Add for Vec3 {
    type Output = Self;
    fn add(self, other: Self) -> Self {
        Self::new(self.x + other.x, self.y + other.y, self.z + other.z)
    }
}

impl Mul<f32> for Vec3 {
    type Output = Self;
    fn mul(self, rhs: f32) -> Self {
        Self::new(self.x * rhs, self.y * rhs, self.z * rhs)
    }
}

#[derive(Clone, Debug)]
pub struct EntitySnapshot {
    pub id: Uuid,
    pub coherence: f64,
    pub energy: f64,
}

#[derive(Clone, Copy, Debug)]
pub struct BiosphereObservation {
    pub population: usize,
    pub mean_coherence: f64,
}

#[derive(Clone, Debug)]
pub struct BiomeObservation {
    pub name: &'static str,
    pub population: usize,
    pub mean_coherence: f64,
    pub entropy: f64,
    pub stability: f64,
    pub entities: Vec<EntitySnapshot>,
}

#[derive(Clone, Debug)]
pub struct WorldSnapshot {
    pub tick: u64,
    pub biosphere: BiosphereObservation,
    pub biomes: Vec<BiomeObservation>,
}