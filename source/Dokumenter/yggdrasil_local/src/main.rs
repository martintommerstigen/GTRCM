mod biome;
mod climate;
mod entity;
mod eternal_room;
mod math;
mod observatory;
mod types;
mod world;

use eternal_room::EternalRoom;

fn main() {

    let mut room = EternalRoom::new();

    let dt = 0.1;
    let mut tick: u64 = 0;

    loop {

        room.tick(dt);

        let snapshot = room.observe(tick);

        // global info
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

        tick += 1;
    }
}