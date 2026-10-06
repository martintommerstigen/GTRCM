mod core;
mod network_skin;
mod types;

use std::sync::mpsc;

use core::Core;
use network_skin::NetworkSkin;

fn main() {

    let (net_tx, core_rx) = mpsc::channel();
    let (core_tx, net_rx) = mpsc::channel();

    NetworkSkin::spawn(net_tx, net_rx);
    Core::spawn(core_rx, core_tx);

    println!("🌐 RFP4 Torrent Node Running");

    loop {
        std::thread::sleep(std::time::Duration::from_secs(1));
    }
}