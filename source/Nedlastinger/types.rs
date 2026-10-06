// src/types.rs

#[derive(Clone, Debug)]
pub struct EntitySnapshot {
    pub id: uuid::Uuid,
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
    pub entities: Vec<EntitySnapshot>, // Nå med full oppløsning
}

#[derive(Clone, Debug)]
pub struct WorldSnapshot {
    pub tick: u64,
    pub biosphere: BiosphereObservation,
    pub biomes: Vec<BiomeObservation>,
}