mod emitter;

use emitter::DoubleSlitEmitter;
use std::{thread, time::Duration};

fn main() {

    println!("Double Slit Experiment");

    let emitter = DoubleSlitEmitter::new();

    let mut t: f32 = 0.0;

    // toggles
    let use_observer = false; // ← bytt til true

    loop {

        emitter.emit_source(t);

        emitter.emit_barrier();

        if use_observer {
            emitter.observe_slits();
        }

        t += 1.0;

        thread::sleep(Duration::from_millis(30));
    }
}