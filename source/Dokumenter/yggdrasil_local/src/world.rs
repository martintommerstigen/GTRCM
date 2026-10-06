use rand::Rng;

use crate::biome::Biome;
use crate::entity::Entity;
use crate::climate::Climate;
use crate::types::{
    WorldSnapshot,
    BiosphereObservation,
    BiomeObservation,
    EntityObservation,
};

pub struct World {
    pub climate: Climate,
    pub entities: Vec<Option<Entity>>,
    pub biomes: Vec<Biome>,
}

impl World {

    pub fn new() -> Self {

        let mut rng = rand::thread_rng();

        let mut entities = Vec::new();

        for _ in 0..300 {
            entities.push(Some(Entity::new(
                rng.gen_range(0.3..0.7),
                rng.gen_range(4.0..8.0),
            )));
        }

        let mut biomes = vec![
            Biome::new("primordial", 0.2, 1.2, 0.03, 20000),
            Biome::new("ocean",      0.35,1.0, 0.03, 30000),
            Biome::new("reef",       0.5, 0.9, 0.025,15000),
            Biome::new("forest",     0.6, 0.8, 0.02, 25000),
            Biome::new("savanna",    0.55,0.7, 0.02, 20000),
            Biome::new("desert",     0.45,0.5, 0.02, 12000),
            Biome::new("tundra",     0.5, 0.6, 0.02, 15000),
            Biome::new("alpine",     0.65,0.4, 0.02, 8000),
        ];

        for (i, _) in entities.iter().enumerate() {
            let b = rng.gen_range(0..biomes.len());
            biomes[b].entity_ids.push(i);
        }

        Self {
            climate: Climate::new(),
            entities,
            biomes,
        }
    }

    pub fn step(&mut self, dt: f64) {

        // ------------------------
        // GLOBAL KLIMA
        // ------------------------

        self.climate.tick(dt);

        let climate_flux = self.climate.resource_flux;
        let climate_entropy = self.climate.entropy_base;

        let mut births: Vec<(usize, Entity)> = Vec::new();

        for (biome_id, biome) in self.biomes.iter_mut().enumerate() {

            // klima påvirker biome-feltet
            biome.resource_flux = biome.resource_flux * 0.5 + climate_flux * 0.5;
            biome.base_entropy = climate_entropy;

            biome.tick_field(dt);

            let flux_share = biome.flux_share();

            for &id in &biome.entity_ids {

                if id >= self.entities.len() {
                    continue;
                }

                if let Some(e) = &mut self.entities[id] {

                    e.tick(
                        biome.ambient_coherence,
                        flux_share,
                        biome.entropy,
                        dt,
                    );

                    if e.can_reproduce() {
                        births.push((biome_id, e.reproduce()));
                    }
                }
            }
        }

        // ------------------------
        // FØDSEL
        // ------------------------

        for (biome_id, child) in births {

            let id = self.entities.len();
            self.entities.push(Some(child));

            if biome_id < self.biomes.len() {
                self.biomes[biome_id].entity_ids.push(id);
            }
        }

        // ------------------------
        // DØD
        // ------------------------

        for e in &mut self.entities {
            if let Some(ent) = e {
                if !ent.alive() {
                    *e = None;
                }
            }
        }

        // ------------------------
        // RYDDE BIOME-LISTER
        // ------------------------

        for biome in &mut self.biomes {
            biome.entity_ids.retain(|&id| {
                id < self.entities.len() &&
                self.entities[id].is_some()
            });
        }

        // --------------------------------
        // PRIMORDIAL KOLLAPS
        // --------------------------------

        let primordial_index = self.biomes
            .iter()
            .position(|b| b.name == "primordial");

        if let Some(p_idx) = primordial_index {

            let mut pop = 0;
            let mut coh = 0.0;

            for e in &self.entities {
                if let Some(ent) = e {
                    pop += 1;
                    coh += ent.coherence;
                }
            }

            if pop > 0 {

                let mean = coh / pop as f64;

                if mean > 0.46 {

                    let primordial_entities =
                        self.biomes[p_idx].entity_ids.clone();

                    let ocean_index = self.biomes
                        .iter()
                        .position(|b| b.name == "ocean")
                        .unwrap_or(0);

                    for id in primordial_entities {

                        if ocean_index < self.biomes.len() {
                            self.biomes[ocean_index].entity_ids.push(id);
                        }

                    }

                    self.biomes.remove(p_idx);
                }
            }
        }
    }

    pub fn snapshot(&self, tick: u64) -> WorldSnapshot {

        let mut pop = 0;
        let mut coh_sum = 0.0;

        for e in &self.entities {
            if let Some(ent) = e {
                pop += 1;
                coh_sum += ent.coherence;
            }
        }

        let mean_coherence = if pop > 0 {
            coh_sum / pop as f64
        } else {
            0.0
        };

        let biosphere = BiosphereObservation {
            population: pop,
            mean_coherence,
        };

        let mut biome_obs = Vec::new();

        for b in &self.biomes {

            let mut b_pop = 0;
            let mut b_coh = 0.0;

            let mut ents = Vec::new();

            for &id in &b.entity_ids {

                if id >= self.entities.len() {
                    continue;
                }

                if let Some(e) = &self.entities[id] {

                    b_pop += 1;
                    b_coh += e.coherence;

                    ents.push(EntityObservation {
                        id: e.id,
                        coherence: e.coherence,
                        energy: e.energy,
                    });
                }
            }

            let mean = if b_pop > 0 {
                b_coh / b_pop as f64
            } else {
                0.0
            };

            biome_obs.push(BiomeObservation {
                name: b.name,
                population: b_pop,
                mean_coherence: mean,
                entropy: b.entropy,
                stability: b.ambient_coherence,
                entities: ents,
            });
        }

        WorldSnapshot {
            tick,
            biosphere,
            biomes: biome_obs,
        }
    }
}