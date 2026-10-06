mod biome;
mod climate;
mod entity;
mod eternal_room;
mod math;
mod observatory;
mod types;
mod world;
mod relational_link;

use eternal_room::EternalRoom;
use relational_link::RelationalExporter;

use std::thread;
use std::time::Duration;

fn main() {

    let mut room = EternalRoom::new();

    let exporter = RelationalExporter::new();

    let dt = 0.1;
    let mut tick: u64 = 0;

    loop {

        // ------------------------
        // SIMULASJON
        // ------------------------

        room.tick(dt);

        let snapshot = room.observe(tick);

        // ------------------------
        // TERMINAL OUTPUT
        // ------------------------

        print!(
            "{:>6} | P{:>6} C{:>5.3}",
            snapshot.tick,
            snapshot.biosphere.population,
            snapshot.biosphere.mean_coherence,
        );

        for b in &snapshot.biomes {

            let name = &b.name[..b.name.len().min(3)];

            print!(
                " | {:<3} p{:>4} c{:>5.3} e{:>4.2} s{:>4.2}",
                name,
                b.population,
                b.mean_coherence,
                b.entropy,
                b.stability,
            );
        }

        println!();

        // ------------------------
        // RELATIONAL EXPORT
        // ------------------------

        exporter.export_snapshot(&snapshot);

        tick += 1;

        // ------------------------
        // OBSERVATION RATE
        // ------------------------

        thread::sleep(
            Duration::from_millis(40)
        );
    }
}
