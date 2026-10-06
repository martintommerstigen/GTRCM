use uuid::Uuid;

#[derive(Clone)]
pub struct EntityObservation {
    pub id: Uuid,
    pub coherence: f64,
    pub energy: f64,
}

#[derive(Clone)]
pub struct BiomeObservation {
    pub name: &'static str,
    pub population: usize,
    pub mean_coherence: f64,
    pub entropy: f64,
    pub stability: f64,
    pub entities: Vec<EntityObservation>,
}

#[derive(Clone)]
pub struct BiosphereObservation {
    pub population: usize,
    pub mean_coherence: f64,
}

#[derive(Clone)]
pub struct WorldSnapshot {
    pub tick: u64,
    pub biosphere: BiosphereObservation,
    pub biomes: Vec<BiomeObservation>,
}