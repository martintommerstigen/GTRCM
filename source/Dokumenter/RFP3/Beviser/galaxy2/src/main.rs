mod emitter;

use emitter::GalaxyEmitter;
use std::{thread, time::Duration};

fn main() {

    println!("Galaxy Lab (Quantum-driven)");

    let emitter = GalaxyEmitter::new();

    let mut t: f32 = 0.0;

    loop {

        emitter.emit_galaxy(t);

        t += 1.0;

        thread::sleep(Duration::from_millis(30));
    }
}