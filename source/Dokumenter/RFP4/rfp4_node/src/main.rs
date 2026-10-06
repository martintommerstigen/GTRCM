mod packet;
mod emitter;
mod observer;
mod control;

use std::{thread, time::Duration};
use std::sync::{Arc, Mutex};

use emitter::Emitter;
use observer::Observer;
use control::{ControlState, spawn_control_thread};

fn main() {

    println!("=== RFP4 NODE + CONTROL ===");

    let control = Arc::new(Mutex::new(ControlState::new()));

    spawn_control_thread(control.clone());

    let port: u16 = 52550;

let emitter = Emitter::new(port, "255.255.255.255:52550");

    let mut observer =
        Observer::new(52550, control.clone());

    let mut t: f32 = 0.0;

    loop {

        emitter.emit(t);

        observer.step();

        t += 0.05;

        thread::sleep(Duration::from_millis(16));
    }
}