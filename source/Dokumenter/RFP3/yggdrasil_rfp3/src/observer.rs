// observer.rs

use crate::world::World;
use crate::types::{BiosphereObservation, PopulationObservation};

pub fn observe_biosphere(world: &World) -> BiosphereObservation {
    BiosphereObservation {
        ambient_coherence: world.room.ambient_coherence,
        ambient_entropy: world.room.ambient_entropy,
        field_stability: world.room.field_stability,
        resource_flux: world.room.climate.resource_flux,
        season_phase: world.room.climate.season_phase,
    }
}

pub fn observe_population(world: &World) -> PopulationObservation {
    let count = world.room.entities.len();

    if count == 0 {
        return PopulationObservation {
            count: 0,
            mean_coherence: 0.0,
            mean_energy: 0.0,
        };
    }

    let sum_c: f64 = world.room.entities.iter().map(|e| e.coherence).sum();
    let sum_e: f64 = world.room.entities.iter().map(|e| e.energy).sum();

    PopulationObservation {
        count,
        mean_coherence: sum_c / count as f64,
        mean_energy: sum_e / count as f64,
    }
}