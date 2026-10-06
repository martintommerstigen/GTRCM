use crate::room::Room;
use crate::entity::Entity;
use std::collections::BTreeMap;

pub fn run_attractor_sweep() {
    println!("=== GTRCM MIKROSKOP: JAKTEN PÅ .168 ===");
    
    // Vi skanner i bittesmå steg for å finne resonans-fluxen
    let test_fluxes = vec![0.1030, 0.1031, 0.1032, 0.1033, 0.1034, 0.1035, 0.1036, 0.1037, 0.1038, 0.1039];
    
    for flux in test_fluxes {
        let env_name = format!("Flux: {:.2}", flux);
        test_environment(0.40, flux, &env_name);
    }
}

fn test_environment(base_entropy: f64, flux: f64, env_name: &str) {
    let mut lab = Room::new(base_entropy, flux, 0.1); 
    let num_entities = 10_000;
    
    for i in 0..num_entities {
        let initial_coherence = i as f64 / num_entities as f64;
        lab.entities.push(Entity::new(initial_coherence, 0.5));
    }

    let dt = 0.1;
    let warmup_ticks = 15_000; // Ekstra lang oppvarming for å la E stabilisere seg
    let measurement_ticks = 1_000;

    for _ in 0..warmup_ticks {
        lab.update_field_memory(dt);
        let ac = lab.ambient_coherence;
        let ae = lab.ambient_entropy;
        let current_flux = lab.resource_flux;
        for e in &mut lab.entities {
            e.tick_local(ac, ae, current_flux, dt);
        }
    }

    let frozen_coherence = lab.ambient_coherence;
    let frozen_entropy = lab.ambient_entropy;

    let mut sum_coherence = vec![0.0; lab.entities.len()];
    for _ in 0..measurement_ticks {
        for (i, e) in lab.entities.iter_mut().enumerate() {
            e.tick_local(frozen_coherence, frozen_entropy, flux, dt);
            sum_coherence[i] += e.coherence;
        }
    }

    let final_coherences: Vec<f64> = sum_coherence.iter().map(|s| s / measurement_ticks as f64).collect();

    let mut histogram: BTreeMap<i32, usize> = BTreeMap::new();
    for &val in &final_coherences {
        let bucket = (val * 1000.0).round() as i32;
        *histogram.entry(bucket).or_insert(0) += 1;
    }

    println!("\n>>> {}", env_name);
    println!("Landskap frosset: C={:.3}, E={:.3}", frozen_coherence, frozen_entropy);
    
    for (&bucket, &count) in &histogram {
        if count > 50 { 
            let phase = bucket as f64 / 1000.0;
            // Hvis vi treffer nær 0.168, markerer vi det med stjerner!
            let marker = if phase >= 0.160 && phase <= 0.175 { "   <-- TARGET ACQUIRED! ***" } else { "" };
            let bar = "█".repeat((count as f64 / 50.0).ceil() as usize);
            println!("{:<10.5} | {:<10} | {}{}", phase, count, bar, marker);
        }
    }
}