mod emitter;

use emitter::Observer;
use std::{thread, time::Duration};

fn main() {

    println!("Observer active");

    let observer = Observer::new();

    let mut t: f32 = 0.0;

    loop {

        observer.observe(t);

        t += 1.0;

        thread::sleep(Duration::from_millis(30));
    }
}