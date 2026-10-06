mod biome;
mod climate;
mod entity;
mod eternal_room;
mod math;
mod types;
mod world;
mod relational_sender;

use eternal_room::EternalRoom;
use relational_sender::RelationalSender;

fn main() {
    let mut room = EternalRoom::new();

    // Node-ID kan sees som en slags "DNA-signatur"
    let sender = RelationalSender::new(1, "127.0.0.1:4000");

    let dt: f64 = 0.1;
    let mut tick: u64 = 0;

    loop {
        // Simuler verden som før
        room.tick(dt);

        // Observer nåtids-tilstand
        let snapshot = room.observe(tick);

        // Send relasjonell signatur over nettverk (autonom projeksjon)
        sender.send_full(&snapshot);

        // Eksisterende utskrift beholdes uendret
        println!(
            "{:<6} | POP {:<4} COH {:<8.6} |",
            snapshot.tick,
            snapshot.biosphere.population,
            snapshot.biosphere.mean_coherence
        );

        for b in &snapshot.biomes {
            println!(
                "  {:<10} | pop {:<4} coh {:<8.6} ent {:<8.6} stab {:<8.6}",
                b.name,
                b.population,
                b.mean_coherence,
                b.entropy,
                b.stability
            );
        }

        println!("------------------------------------------------------------");

        tick += 1;
    }
}