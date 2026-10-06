mod core;
mod network;
mod peer;
mod types;

use std::sync::mpsc;

use core::Core;
use network::Network;

fn main() {

    // ----------------------------
    // CHANNELS
    // ----------------------------

    let (net_tx, core_rx) = mpsc::channel();
    let (core_tx, net_rx) = mpsc::channel();

    // ----------------------------
    // NETWORK
    // ----------------------------

    let port = 52550;

    println!("Listening on port {}", port);

    Network::spawn(port, net_tx, net_rx);

    // ----------------------------
    // CORE
    // ----------------------------

    Core::spawn(core_rx, core_tx);

    // ----------------------------
    // BOOTSTRAP (manuell peer)
    // ----------------------------

    println!("Add peers manually via code for now");

    loop {
        std::thread::sleep(std::time::Duration::from_secs(1));
    }
}