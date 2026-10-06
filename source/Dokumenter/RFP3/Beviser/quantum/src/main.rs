mod emitter;

use emitter::QuantumEmitter;
use std::{thread, time::Duration};

fn main() {

    println!("Quantum Lab");

    let emitter = QuantumEmitter::new();
    let mut t = 0.0;

    loop {

        emitter.emit_quantum(t);

        t += 1.0;

        thread::sleep(Duration::from_millis(30));
    }
}