use eframe::egui;
use eframe::egui::{Color32};

use yggdrasil::world::World;

mod camera;
mod snapshot;
mod layout;

use camera::*;
use snapshot::*;
use layout::*;

pub struct Observatory{

    world:World,
    camera:Camera,
    layout:Layout,
}

impl Observatory{

    pub fn new()->Self{

        Self{
            world:World::new(),
            camera:Camera::new(),
            layout:Layout::new(),
        }

    }

}

impl eframe::App for Observatory{

    fn update(&mut self,ctx:&egui::Context,_:&mut eframe::Frame){

        let dt=0.016;

        self.world.step(dt);

        let snap=WorldSnapshot::from_world(&self.world);

        self.layout.update(&snap);

        egui::CentralPanel::default().show(ctx,|ui|{

            let painter=ui.painter();

            let rect=ui.max_rect();
            let center=rect.center();

            for p in &self.layout.points{

                if let Some((pos,scale))=self.camera.project(*p,center){

                    let r=(3.0*scale).clamp(1.0,6.0);

                    painter.circle_filled(pos,r,Color32::WHITE);
                }
            }

        });

        ctx.request_repaint();
    }

}

fn main()->eframe::Result<()>{

    eframe::run_native(

        "Metastable Observatory",

        eframe::NativeOptions::default(),

        Box::new(|_|Box::new(Observatory::new()))
    )
}