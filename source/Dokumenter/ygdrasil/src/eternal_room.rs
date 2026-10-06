//eternal_room.rs

use rand::Rng;
use rand::prelude::SliceRandom;

use crate::biome::Biome;
use crate::entity::Entity;
use crate::types::{Vec3, WorldSnapshot, EntitySnapshot, BiomeObservation, BiosphereObservation};

pub struct EternalRoom {
    pub biomes: Vec<Biome>,
}

impl EternalRoom {

    pub fn new() -> Self {

        // ------------------------------------------------
        // BIOME GEOMETRY
        // ------------------------------------------------
        // Legg biomene på en ring i stedet for en linje
        // Dette hindrer PCA-kollaps i visualisering

        let radius = 20000.0;

        let ocean =
            Biome::new(
                "Ocean",
                Vec3::new(-radius, 0.0, -radius * 0.3),
                0.45, 0.25, 0.8, 0.6, 0.01
            );

        let shore =
            Biome::new(
                "Shore",
                Vec3::new(-radius * 0.4, 0.0, radius * 0.8),
                0.5, 0.2, 1.0, 0.4, 0.02
            );

        let land =
            Biome::new(
                "Land",
                Vec3::new(radius * 0.6, 0.0, radius * 0.6),
                0.55, 0.15, 1.1, 0.3, 0.03
            );

        let air =
            Biome::new(
                "Air",
                Vec3::new(radius, 0.0, -radius * 0.2),
                0.6, 0.1, 1.3, 0.15, 0.06
            );

        let fresh =
            Biome::new(
                "Freshwater",
                Vec3::new(0.0, 0.0, -radius),
                0.5, 0.08, 0.9, 0.5, 0.015
            );

        let mut room = Self {
            biomes: vec![ocean, shore, land, air, fresh],
        };

        // ------------------------------------------------
        // NEIGHBOR GRAPH
        // ------------------------------------------------

        room.biomes[0].neighbors = vec![1,4];
        room.biomes[1].neighbors = vec![0,2];
        room.biomes[2].neighbors = vec![1,3];
        room.biomes[3].neighbors = vec![2,4];
        room.biomes[4].neighbors = vec![3,0];

        // ------------------------------------------------
        // INITIAL POPULATION
        // ------------------------------------------------

        let mut rng = rand::thread_rng();

        for i in 0..500 {

            let c = i as f64 / 500.0;

            let mut e = Entity::new(c, 0.5);

            let center = room.biomes[0].original_center;

            // spre entiteter rundt biome-senter
            e.pos = Vec3::new(
                center.x + rng.gen_range(-200.0..200.0),
                0.0,
                center.z + rng.gen_range(-200.0..200.0),
            );

            room.biomes[0].entities.push(e);
        }

        room
    }

    pub fn tick(&mut self, dt: f64) {

    for biome in &mut self.biomes {
        biome.tick_field(dt);
    }

    let mut migrations = Vec::new();

    for (_idx, biome) in self.biomes.iter_mut().enumerate() {

        let entropy = biome.effective_entropy();
        let flux = biome.resource_flux;
        let leak = biome.energy_leak;
        let ac = biome.ambient_coherence;
        let center = biome.original_center;

        let mut i = 0;

        while i < biome.entities.len() {

            // ---------- MUTABLE ENTITY PHASE ----------
            {
                let ent = &mut biome.entities[i];

                ent.tick_local(ac, entropy, flux, leak, dt);

                // biome gravity
                let drift_x = center.x - ent.pos.x;
                let drift_z = center.z - ent.pos.z;

                ent.pos.x += drift_x * 0.0005;
                ent.pos.z += drift_z * 0.0005;
            }
            // mutable borrow avsluttes her

            let coherence = biome.entities[i].coherence;
            let energy = biome.entities[i].energy;

            let res = biome.local_resonance(coherence);

            if res < 0.4 && energy > 0.2 {

                let mut rng = rand::thread_rng();

                if rng.gen_bool(0.02) {

                    if let Some(&target) =
                        biome.neighbors.choose(&mut rng)
                    {
                        let mut e = biome.entities.remove(i);

                        e.energy = 0.2;

                        migrations.push((target, e));

                        continue;
                    }
                }
            }

            i += 1;
        }
    }

    for (t, e) in migrations {
        self.biomes[t].entities.push(e);
    }
}

    pub fn observe(&self) -> WorldSnapshot {

        let mut total_pop = 0;
        let mut sum_c = 0.0;

        let b_obs =
            self.biomes
                .iter()
                .map(|b| {

                    total_pop += b.population();

                    sum_c +=
                        b.mean_coherence()
                        * b.population() as f64;

                    BiomeObservation {
                        name: b.name,
                        population: b.population(),
                        mean_coherence: b.mean_coherence(),
                        entropy: b.effective_entropy(),
                        stability: b.stability,

                        entities:
                            b.entities
                                .iter()
                                .map(|e| EntitySnapshot {
                                    id: e.id,
                                    coherence: e.coherence,
                                    energy: e.energy
                                })
                                .collect(),
                    }
                })
                .collect();

        WorldSnapshot {

            tick: 0,

            biosphere: BiosphereObservation {

                population: total_pop,

                mean_coherence:
                    if total_pop > 0 {
                        sum_c / total_pop as f64
                    } else {
                        0.5
                    },
            },

            biomes: b_obs,
        }
    }
}