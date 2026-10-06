mod emitter;

use emitter::OrbitEmitter;
use std::{thread, time::Duration};

fn main() {

    println!("Orbit Lab");

    let emitter = OrbitEmitter::new();

    loop {

        emitter.emit_orbit();

        thread::sleep(Duration::from_millis(30));
    }
}