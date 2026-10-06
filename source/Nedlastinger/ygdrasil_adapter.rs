// ygdrasil_adapter.rs
use relational_core::types::{RelationalVector, Scalar, REL_DIM};

// Du vil justere disse importene til dine faktiske moduler
use crate::world::World;
use crate::biome::Biome;
use crate::entity::Entity;
use crate::climate::Climate;

// Hjelpefunksjoner for robuste, normaliserte skalarer i [0,1]
fn clamp01(x: f32) -> f32 { x.max(0.0).min(1.0) }

fn mean(values: impl Iterator<Item = f32>) -> f32 {
    let mut sum = 0.0;
    let mut n = 0.0;
    for v in values {
        sum += v;
        n += 1.0;
    }
    if n == 0.0 { 0.0 } else { sum / n }
}

// En enkel gradientmåler over biomer (kan raffineres senere)
fn biome_gradient(world: &World) -> f32 {
    // Eksempel: forskjell i klima/biome-indekser mellom naboer
    // Juster etter dine datastrukturer
    let mut acc = 0.0;
    let mut count = 0.0;

    for (a, b) in world.biome_neighbor_pairs() {
        // Anta at Biome har en eller annen skalar signatur (f.eks. temperatur/fukt)
        let da = a.signature_scalar();
        let db = b.signature_scalar();
        acc += (da - db).abs();
        count += 1.0;
    }
    if count == 0.0 { 0.0 } else { clamp01(acc / count) }
}

// Entropi-aktig variabilitet: hvor ujevnt fordelt tilstandene er
fn variability(world: &World) -> f32 {
    let vals = world
        .entities()
        .map(|e| e.activity_scalar()); // juster til passende mål

    // enkel proxy: gjennomsnittlig absolutt avvik fra mean
    let m = mean(world.entities().map(|e| e.activity_scalar()));
    let mut acc = 0.0;
    let mut n = 0.0;
    for e in world.entities() {
        acc += (e.activity_scalar() - m).abs();
        n += 1.0;
    }
    if n == 0.0 { 0.0 } else { clamp01(acc / n) }
}

// Kompleksitet: diversitet i biomer/entiteter
fn complexity(world: &World) -> f32 {
    let biome_kinds = world.unique_biome_kinds() as f32;
    let entity_kinds = world.unique_entity_kinds() as f32;
    clamp01((biome_kinds + entity_kinds) / 20.0) // skaleringsfaktor justeres empirisk
}

// Plastisitet: hvor responsivt systemet er (f.eks. hvor raskt entiteter endrer seg)
fn plasticity(world: &World) -> f32 {
    let change_rate = mean(world.entities().map(|e| e.change_rate_scalar()));
    clamp01(change_rate)
}

// Aktivitet: global endringstakt i klima/entiteter
fn activity(world: &World) -> f32 {
    let climate_delta = world.climate().delta_magnitude(); // juster til din API
    let entity_delta = mean(world.entities().map(|e| e.delta_magnitude()));
    clamp01(0.5 * climate_delta + 0.5 * entity_delta)
}

// Koherens: stabilitet/konsistens (1 - støy/gradient)
fn coherence(world: &World) -> f32 {
    let grad = biome_gradient(world);
    let var = variability(world);
    clamp01(1.0 - 0.5 * grad - 0.5 * var)
}

// Strukturell spenning: gradienter og konflikter i feltet
fn tension(world: &World) -> f32 {
    let grad = biome_gradient(world);
    clamp01(grad)
}

// Hovedprojeksjon: World -> RelationalVector
pub fn project_relational_vector(world: &World) -> RelationalVector {
    let mut v = [0.0; REL_DIM];

    v[0] = coherence(world);     // GlobalCoherence
    v[1] = activity(world);      // DynamicActivity
    v[2] = tension(world);       // StructuralTension
    v[3] = variability(world);   // EntropicVariability
    v[4] = complexity(world);    // TopologicalComplexity
    v[5] = plasticity(world);    // AdaptivePlasticity

    RelationalVector { values: v }
}