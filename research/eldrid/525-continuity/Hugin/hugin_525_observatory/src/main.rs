mod app;
mod network;
mod perception;
mod render;
mod simulation;

fn main() -> eframe::Result<()> {
    eframe::run_native(
        "Hugin 525 Observatory (isolert fork)",
        eframe::NativeOptions::default(),
        Box::new(|cc| Box::new(app::HuginApp::new(cc))),
    )
}