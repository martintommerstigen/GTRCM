use std::sync::mpsc;

use eframe::egui;

use crate::types::CoreSnapshot;

pub struct UISkin {

    tx: mpsc::Sender<(f32, f32)>,
    rx: mpsc::Receiver<CoreSnapshot>,

    last: Option<CoreSnapshot>,
    show_high: bool,
}

impl UISkin {

    pub fn new(
        tx: mpsc::Sender<(f32, f32)>,
        rx: mpsc::Receiver<CoreSnapshot>,
    ) -> Self {

        Self {
            tx,
            rx,
            last: None,
            show_high: true,
        }
    }
}

impl eframe::App for UISkin {

    fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {

        while let Ok(s) = self.rx.try_recv() {
            self.last = Some(s);
        }

        egui::CentralPanel::default().show(ctx, |ui| {

            ui.heading("Hugin (Mac)");

            if let Some(snap) = &self.last {

                ui.label(format!("Nodes: {}", snap.nodes.len()));
                ui.label(format!("Coherence: {:.3}", snap.global_coherence));

                if ui.button("Toggle filter").clicked() {
                    self.show_high = !self.show_high;
                }

                for n in &snap.nodes {

                    if self.show_high && n.coherence < 0.8 {
                        continue;
                    }

                    ui.label(format!(
                        "id:{} pos:{:.2},{:.2} coh:{:.2}",
                        n.id,
                        n.pos[0],
                        n.pos[2],
                        n.coherence
                    ));
                }
            }

            if ui.button("Focus 13.37").clicked() {
                let _ = self.tx.send((13.37, 0.0));
            }
        });

        ctx.request_repaint();
    }
}