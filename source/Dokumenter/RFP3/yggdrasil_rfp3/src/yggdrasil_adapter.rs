use relational_core2::types::{RelationalVector, REL_DIM};

use crate::world::World;

fn clamp01(x: f32) -> f32 {
    x.max(0.0).min(1.0)
}

fn mean(values: impl Iterator<Item = f32>) -> f32 {
    let mut sum = 0.0;
    let mut n = 0.0;

    for v in values {
        sum += v;
        n += 1.0;
    }

    if n == 0.0 { 0.0 } else { sum / n }
}

fn variability(world: &World) -> f32 {

    let m =
        mean(
            world.room.biomes
                .iter()
                .flat_map(|b| b.entities.iter())
                .map(|e| e.coherence as f32)
        );

    let mut acc = 0.0;
    let mut n = 0.0;

    for biome in &world.room.biomes {
        for e in &biome.entities {
            acc += ((e.coherence as f32) - m).abs();
            n += 1.0;
        }
    }

    if n == 0.0 {
        0.0
    } else {
        clamp01(acc / n)
    }
}

fn complexity(world: &World) -> f32 {

    let biome_count = world.room.biomes.len() as f32;

    let entity_count: f32 =
        world.room.biomes
            .iter()
            .map(|b| b.entities.len() as f32)
            .sum();

    clamp01((biome_count + entity_count.sqrt()) / 100.0)
}

fn plasticity(world: &World) -> f32 {

    mean(
        world.room.biomes
            .iter()
            .flat_map(|b| b.entities.iter())
            .map(|e| (e.energy as f32).sqrt())
    )
}

fn activity(world: &World) -> f32 {

    let energy =
        mean(
            world.room.biomes
                .iter()
                .flat_map(|b| b.entities.iter())
                .map(|e| e.energy as f32)
        );

    clamp01(energy)
}

fn coherence(world: &World) -> f32 {

    let m =
        mean(
            world.room.biomes
                .iter()
                .flat_map(|b| b.entities.iter())
                .map(|e| e.coherence as f32)
        );

    clamp01(m)
}

fn tension(world: &World) -> f32 {

    let mut acc = 0.0;
    let mut n = 0.0;

    for biome in &world.room.biomes {

        let center = biome.original_center;

        for e in &biome.entities {

            let dx = e.pos.x - center.x;
            let dz = e.pos.z - center.z;

            let dist = (dx*dx + dz*dz).sqrt();

            acc += dist;
            n += 1.0;
        }
    }

    if n == 0.0 {
        return 0.0;
    }

    let avg = acc / n;

    clamp01((avg * 0.00005).tanh())
}

pub fn project_relational_vector(world: &World) -> RelationalVector {

    let mut v = [0.0; REL_DIM];

    v[0] = coherence(world);      // GlobalCoherence
    v[1] = activity(world);       // DynamicActivity
    v[2] = tension(world);        // StructuralTension
    v[3] = variability(world);    // EntropicVariability
    v[4] = complexity(world);     // TopologicalComplexity
    v[5] = plasticity(world);     // AdaptivePlasticity

    RelationalVector { values: v }
}
