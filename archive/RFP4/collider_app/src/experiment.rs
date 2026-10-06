use std::fs::File;
use std::io::Write;

use crate::core::Core;

pub fn run_threshold_sweep() {

    let mut file = File::create("results.csv").unwrap();

    writeln!(file, "energy,max_clusters,min_coherence").unwrap();

    let mut core = Core::new();

    for strength in (1..=100).step_by(2) {

        core.reset();

        core.inject_collider_pulse([0.0, 0.0], strength as f32, 0.3);

        let mut max_clusters = 0;
        let mut min_coherence = 1.0;

        // 🔥 viktig: observer hele dynamikken
        for _ in 0..200 {

            core.tick(0.016);

            let (coh, _, clusters) = core.metrics();

            if clusters > max_clusters {
                max_clusters = clusters;
            }

            if coh < min_coherence {
                min_coherence = coh;
            }
        }

        writeln!(
            file,
            "{},{},{}",
            strength,
            max_clusters,
            min_coherence
        ).unwrap();

        println!(
            "E={} → max_clusters={}, min_coh={:.3}",
            strength,
            max_clusters,
            min_coherence
        );
    }

    println!("✅ results.csv skrevet");
}