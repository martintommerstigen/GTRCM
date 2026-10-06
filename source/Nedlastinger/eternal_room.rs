use rand::Rng;
use rand::prelude::SliceRandom;

use crate::biome::Biome;
use crate::entity::Entity;
use crate::types::{BiomeObservation, BiosphereObservation, WorldSnapshot, EntitySnapshot};

pub struct EternalRoom {
    pub biomes: Vec<Biome>,
    pub ambient_coherence: f64,
    pub ambient_entropy: f64,
    pub field_stability: f64,
}

impl EternalRoom {
    pub fn new() -> Self {
        let mut ocean = Biome::new("Ocean", 0.45, 0.25, 0.8, 0.6, 0.01);
        let mut shore = Biome::new("Shore", 0.5, 0.2, 1.0, 0.4, 0.02);
        let mut land = Biome::new("Land", 0.55, 0.15, 1.1, 0.3, 0.03);
        let mut air = Biome::new("Air", 0.6, 0.1, 1.3, 0.15, 0.06);
        let mut fresh = Biome::new("Freshwater", 0.5, 0.08, 0.9, 0.5, 0.015);

        ocean.neighbors = vec![1];
        shore.neighbors = vec![0, 2, 4];
        land.neighbors = vec![1, 3];
        air.neighbors = vec![2];
        fresh.neighbors = vec![1];

        let mut room = Self {
            biomes: vec![ocean, shore, land, air, fresh],
            ambient_coherence: 0.5,
            ambient_entropy: 0.05,
            field_stability: 0.8,
        };

        for i in 0..500 {
            let c = i as f64 / 500.0;
            room.biomes[0].entities.push(Entity::new(c, 0.5));
        }

        room
    }

    pub fn tick(&mut self, dt: f64) {
        for biome in &mut self.biomes {
            biome.tick_field(dt);
        }

        let mut migrations: Vec<(usize, Entity)> = Vec::new();

        for (i, biome) in self.biomes.iter_mut().enumerate() {
            let entropy = biome.effective_entropy();
            let flux = biome.resource_flux;
            let energy_leak = biome.energy_leak;

            let mut idx = 0;
            while idx < biome.entities.len() {
                let mut e = biome.entities[idx].clone();

                e.tick_local(
                    biome.ambient_coherence,
                    entropy,
                    flux,
                    energy_leak,
                    dt,
                );

                let local_res = biome.local_resonance(e.coherence);

                if local_res < 0.4 && e.energy > 0.2 {
                    let mut rng = rand::thread_rng();
                    if rng.gen_bool(0.02) {
                        if let Some(target) = biome.neighbors.choose(&mut rng) {
                            migrations.push((*target, e));
                            biome.entities.remove(idx);
                            continue;
                        }
                    }
                }

                biome.entities[idx] = e;
                idx += 1;
            }
        }

        for (target, e) in migrations {
            self.biomes[target].entities.push(e);
        }
    }

    pub fn observe(&self, tick: u64) -> WorldSnapshot {
        let mut total_pop = 0usize;
        let mut global_sum_c = 0.0;
        let mut biomes_out = Vec::new();

        for b in &self.biomes {
            let pop = b.entities.len();
            let mut entities_snaps = Vec::new();
            let mut biome_sum_c = 0.0;

            for e in &b.entities {
                biome_sum_c += e.coherence;
                entities_snaps.push(EntitySnapshot {
                    id: e.id,
                    coherence: e.coherence,
                    energy: e.energy,
                });
            }

            let mean_c = if pop > 0 { biome_sum_c / pop as f64 } else { 0.0 };
            total_pop += pop;
            global_sum_c += biome_sum_c;

            biomes_out.push(BiomeObservation {
                name: b.name,
                population: pop,
                mean_coherence: mean_c,
                entropy: b.effective_entropy(),
                stability: b.stability,
                entities: entities_snaps, // Her sendes de faktiske partiklene
            });
        }

        WorldSnapshot {
            tick,
            biosphere: BiosphereObservation {
                population: total_pop,
                mean_coherence: if total_pop > 0 { global_sum_c / total_pop as f64 } else { 0.0 },
            },
            biomes: biomes_out,
        }
    }
}