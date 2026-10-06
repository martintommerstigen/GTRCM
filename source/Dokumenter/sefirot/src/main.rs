mod relational_link;
use sefirot::network::SefirotNetwork;
use relational_link::SefirotLink;

use rand::Rng;
use std::time::Duration;
use std::thread;

fn main() {

    println!("==================================================");
    println!(" SEFIROT KOGNITIV MOTOR v1.3 - FULL TELEMETRY ");
    println!("==================================================");

    let link = SefirotLink::new();

    let mut network = SefirotNetwork::new();

    let mut rng = rand::thread_rng();

    let initial_population = 2000;

    println!("-> Spinner opp {} kognitive noder...", initial_population);

    for _ in 0..initial_population {

        let weights = [
            rng.gen_range(0.0..1.0),
            rng.gen_range(0.0..1.0),
            rng.gen_range(0.0..1.0),
            rng.gen_range(0.0..1.0),
            rng.gen_range(0.0..1.0),
            rng.gen_range(0.0..1.0),
            rng.gen_range(0.0..1.0),
        ];

        network.add_neuron(weights);
    }

    let dt = 0.05;

    println!("-> Motoren er online. (Trykk Ctrl+C for å stoppe)\n");

    println!(
        "{:<6} | {:<5} | {:<9} | {:<9} | {:<9} | {:<14} | {:<20} | {:<20}",
        "TICK",
        "POP",
        "MEAN_C",
        "VAR_C",
        "ENERGY",
        "METABOLISME",
        "FIELDS",
        "MEMORY"
    );

    println!("---------------------------------------------------------------------------------------------------------------");

    loop {

        let tick = network.tick_count;

        // ------------------------
        // BAKGRUNNSENERGI (kosmisk støy)
        // ------------------------

        for f in &mut network.fields {

            let noise = rng.gen_range(0.0..0.02);

            f.activation = (f.activation + noise * dt).clamp(0.0, 1.0);
        }

        // ------------------------
        // KOGNITIV PULS
        // ------------------------

        if tick % 600 == 0 {

            let target = rng.gen_range(0..7);

            network.set_focus(
                target,
                rng.gen_range(0.7..1.0)
            );

        } else if tick % 600 == 80 {

            network.clear_focus();
        }

        // ------------------------
        // KJØR MOTOR
        // ------------------------

        network.tick(dt);

        let snap = network.take_snapshot();

        // ------------------------
        // SEND RELASJONER
        // ------------------------

        link.broadcast(&network);

        // ------------------------
        // TELEMETRI
        // ------------------------

        if tick % 60 == 0 {

            let pop = snap.population.max(1);

            // ---- coherence variance ----

            let mut var = 0.0;

            for n in &network.neurons {

                let d = n.coherence - snap.mean_coherence;

                var += d * d;
            }

            var /= pop as f64;

            // ---- mean energy ----

            let mean_energy =
                network.neurons
                    .iter()
                    .map(|n| n.energy)
                    .sum::<f64>() / pop as f64;

            // ---- fields ----

            let fields_str: Vec<String> =
                snap.field_activations
                    .iter()
                    .map(|v| format!("{:.2}", v))
                    .collect();

            // ---- field memory ----

            let memory_str: Vec<String> =
                network.fields
                    .iter()
                    .map(|f| format!("{:.2}", f.memory))
                    .collect();

            // ---- metabolism ----

            let metab =
                format!(
                    "B:{:<3} D:{:<3}",
                    snap.births,
                    snap.deaths
                );

            println!(
                "{:<6} | {:<5} | {:<9.4} | {:<9.4} | {:<9.4} | {:<14} | [{:<18}] | [{:<18}]",
                snap.tick,
                snap.population,
                snap.mean_coherence,
                var,
                mean_energy,
                metab,
                fields_str.join(","),
                memory_str.join(",")
            );
        }

        thread::sleep(
            Duration::from_millis(50)
        );
    }
}
