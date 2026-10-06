mod app;
mod network;
mod perception;
mod render;
mod simulation;

fn main() -> eframe::Result<()> {
    eframe::run_native(
        "Hugin V4_5",
        eframe::NativeOptions::default(),
        Box::new(|cc| Box::new(app::HuginApp::new(cc))),
    )
}