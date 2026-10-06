use eframe::egui;
use ygdrasil_local::world::World;

mod camera;
mod world_snapshot;
mod field_layout;
mod relational_field;

use camera::Camera;
use world_snapshot::WorldSnapshot;
use field_layout::FieldLayout;

use relational_field::{
draw_entities,
draw_relational_field,
draw_reference_grid,
};

pub struct YggdrasilApp {


world: World,
camera: Camera,
layout: FieldLayout,

tick: u64,

show_entities: bool,
show_relations: bool,
show_trails: bool,


}

impl YggdrasilApp {


pub fn new() -> Self {

    Self {

        world: World::new(),
        camera: Camera::new(),
        layout: FieldLayout::new(),

        tick: 0,

        show_entities: true,
        show_relations: true,
        show_trails: true,
    }
}


}

impl eframe::App for YggdrasilApp {


fn update(&mut self, ctx: &egui::Context, _frame: &mut eframe::Frame) {

    let dt = 0.016;

    self.world.step(dt);

    self.tick += 1;

    let snapshot = WorldSnapshot::from_world(
        &self.world,
        self.tick,
    );

    self.layout.sync_from_snapshot(
        &snapshot,
        self.show_trails,
    );

    self.camera.update(ctx, dt as f32);

    egui::CentralPanel::default().show(ctx, |ui| {

        let painter = ui.painter();
        let rect = ui.max_rect();
        let center = rect.center();

        draw_reference_grid(
            painter,
            &self.camera,
            center,
        );

        if self.show_relations {

            draw_relational_field(
                painter,
                &self.camera,
                &snapshot.nodes,
                center,
                self.tick as f32,
            );
        }

        if self.show_entities {

            draw_entities(
                painter,
                &self.camera,
                &snapshot.nodes,
                center,
                self.tick as f32,
            );
        }

    });

    egui::SidePanel::right("layers").show(ctx, |ui| {

        ui.heading("Observatory");

        ui.checkbox(&mut self.show_entities, "Entities");
        ui.checkbox(&mut self.show_relations, "Relational Web");
        ui.checkbox(&mut self.show_trails, "Slow Traces");

        ui.separator();

        ui.label(format!("Tick: {}", self.tick));
        ui.label(format!("Nodes: {}", snapshot.nodes.len()));
    });

    ctx.request_repaint();
}

}

fn main() {

let options = eframe::NativeOptions {

    viewport: egui::ViewportBuilder::default()
        .with_inner_size([1600.0, 900.0])
        .with_title("Yggdrasil Local Observatory"),

    ..Default::default()
};

eframe::run_native(
    "Yggdrasil Local Observatory",
    options,
    Box::new(|_| Box::new(YggdrasilApp::new())),
)
.unwrap();

}
