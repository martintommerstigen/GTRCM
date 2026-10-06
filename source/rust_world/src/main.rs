mod world;
mod entity;
mod simulation;

use simulation::Simulation;
use std::{thread, time::Duration};

fn main() {
    let mut sim: Simulation = Simulation::new(8);
    let dt: f64 = 0.05;

    loop {
        sim.tick(dt);

        let world = &sim.world;

        let mut avg_coherence: f64 = 0.0;
        let mut avg_entropy: f64 = 0.0;
        let mut avg_energy: f64 = 0.0;

        for e in &sim.entities {
            avg_coherence += e.coherence;
            avg_entropy += e.entropy;
            avg_energy += e.energy;
        }

        let n: f64 = sim.entities.len() as f64;
        avg_coherence /= n;
        avg_entropy /= n;
        avg_energy /= n;

        println!(
            "t={:.2} | Coherence={:.3} | Entropy={:.3} | Energy={:.3} | Flux={:.3}",
            sim.time,
            avg_coherence,
            avg_entropy,
            avg_energy,
            world.resource_flux
        );

        thread::sleep(Duration::from_millis(50));
    }
}
