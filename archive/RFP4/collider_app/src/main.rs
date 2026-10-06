mod core;
mod ui;
mod types;
mod experiment;

use ui::App;

fn main() -> eframe::Result<()> {

    let options = eframe::NativeOptions::default();

    eframe::run_native(
        "GTRCM Collider",
        options,
        Box::new(|_| Box::new(App::new())),
    )
}