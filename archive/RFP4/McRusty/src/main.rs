mod core;
mod network_skin;
mod ui_skin;
mod types;

use std::sync::mpsc;

use core::CognitiveCore;
use network_skin::NetworkSkin;
use ui_skin::UISkin;

fn main() -> eframe::Result<()> {

    // ----------------------------
    // CHANNELS (Markov-teppe)
    // ----------------------------

    // Network → Core
    let (net_tx, core_net_rx) = mpsc::channel();

    // Core → Network
    let (core_net_tx, net_rx) = mpsc::channel();

    // UI → Core
    let (ui_tx, core_ui_rx) = mpsc::channel();

    // Core → UI
    let (core_ui_tx, ui_rx) = mpsc::channel();

    // ----------------------------
    // SKINS
    // ----------------------------

    NetworkSkin::spawn(net_tx, net_rx);

    // ----------------------------
    // CORE
    // ----------------------------

    CognitiveCore::spawn(
        core_net_rx,
        core_ui_rx,
        core_net_tx,
        core_ui_tx,
    );

    // ----------------------------
    // UI (Mac)
    // ----------------------------

    let options = eframe::NativeOptions::default();

    eframe::run_native(
        "GTRCM Node (Mac)",
        options,
        Box::new(|_cc| Box::new(UISkin::new(ui_tx, ui_rx))),
    )
}