use rand::Rng;

use crate::world::World;
use crate::types::*;

pub struct EternalRoom {

    pub world: World,
}

impl EternalRoom {

    pub fn new() -> Self {

        Self {

            world: World::new(),
        }
    }

    pub fn tick(&mut self, dt: f64) {

        self.world.step(dt);

        let mut rng = rand::thread_rng();

        for b in 0..self.world.biomes.len() {

            let mut migrants = Vec::new();

            for &id in &self.world.biomes[b].entity_ids {

                if rng.gen::<f64>() < 0.01 {

                    migrants.push(id);
                }
            }

            for id in migrants {

                let target =
                    rng.gen_range(0..self.world.biomes.len());

                if target == b { continue; }

                if let Some(pos) =
                    self.world.biomes[b]
                    .entity_ids
                    .iter()
                    .position(|&x| x == id)
                {

                    self.world.biomes[b]
                        .entity_ids
                        .remove(pos);

                    self.world.biomes[target]
                        .entity_ids
                        .push(id);
                }
            }
        }
    }

    pub fn observe(&self, tick: u64) -> WorldSnapshot {

        self.world.snapshot(tick)
    }
}