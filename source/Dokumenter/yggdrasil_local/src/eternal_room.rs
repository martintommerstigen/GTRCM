use rand::Rng;

use crate::entity::Entity;
use crate::world::World;
use crate::types::*;

pub struct EternalRoom {
    pub world: World,
}

impl EternalRoom {

    pub fn new() -> Self {

        let world = World::new();

        Self { world }
    }

    pub fn tick(&mut self, dt: f64) {

        // kjør universet ett steg
        self.world.step(dt);

        // rydde døde entiteter fra biome-lister
        for biome in &mut self.world.biomes {

            biome.entity_ids.retain(|&id| {

                if id >= self.world.entities.len() {
                    return false;
                }

                self.world.entities[id].is_some()

            });
        }

        // enkel migrasjon mellom biomer
        // (ingen styring – bare diffusjon)

        let mut rng = rand::thread_rng();

        for b in 0..self.world.biomes.len() {

            let mut migrants = Vec::new();

            for &id in &self.world.biomes[b].entity_ids {

                if rng.gen::<f64>() < 0.01 {

                    migrants.push(id);
                }
            }

            for id in migrants {

                let target = rng.gen_range(0..self.world.biomes.len());

                if target == b {
                    continue;
                }

                if let Some(pos) = self.world.biomes[b]
                    .entity_ids
                    .iter()
                    .position(|&x| x == id)
                {
                    self.world.biomes[b].entity_ids.remove(pos);
                    self.world.biomes[target].entity_ids.push(id);
                }
            }
        }
    }

    pub fn observe(&self, tick: u64) -> WorldSnapshot {

        let mut pop = 0;
        let mut coh_sum = 0.0;

        for e in &self.world.entities {

            if let Some(ent) = e {

                pop += 1;
                coh_sum += ent.coherence;
            }
        }

        let mean_coh = if pop > 0 {
            coh_sum / pop as f64
        } else {
            0.0
        };

        let biosphere = BiosphereObservation {
            population: pop,
            mean_coherence: mean_coh,
        };

        let mut biomes_obs = Vec::new();

        for b in &self.world.biomes {

            let mut sum = 0.0;
            let mut count = 0;

            for &id in &b.entity_ids {

                if id >= self.world.entities.len() {
                    continue;
                }

                if let Some(e) = &self.world.entities[id] {

                    sum += e.coherence;
                    count += 1;
                }
            }

            let mean = if count > 0 {
                sum / count as f64
            } else {
                0.0
            };

            biomes_obs.push(BiomeObservation {
                name: b.name,
                population: count,
                mean_coherence: mean,
                entropy: b.entropy,
                stability: b.ambient_coherence,
                entities: Vec::new(),
            });
        }

        WorldSnapshot {
            tick,
            biosphere,
            biomes: biomes_obs,
        }
    }
}