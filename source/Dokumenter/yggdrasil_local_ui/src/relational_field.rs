use eframe::egui::{Color32, Painter, Pos2};

use crate::camera::{Camera, Vec3};
use crate::world_snapshot::NodeSnapshot;



// ------------------------------------------------------------
// GRID
// ------------------------------------------------------------

pub fn draw_reference_grid(
    painter: &Painter,
    camera: &Camera,
    center: Pos2,
) {

    let size = 4000.0;
    let step = 200.0;

    let mut x = -size;

    while x <= size {

        let a = Vec3 { x, y:0.0, z:-size };
        let b = Vec3 { x, y:0.0, z: size };

        let sa = camera.world_to_screen(a,center);
        let sb = camera.world_to_screen(b,center);

        painter.line_segment([sa,sb], (1.0,Color32::from_gray(35)));

        x += step;
    }

    let mut z = -size;

    while z <= size {

        let a = Vec3 { x:-size, y:0.0, z };
        let b = Vec3 { x: size, y:0.0, z };

        let sa = camera.world_to_screen(a,center);
        let sb = camera.world_to_screen(b,center);

        painter.line_segment([sa,sb], (1.0,Color32::from_gray(35)));

        z += step;
    }
}



fn biome_base(node:&NodeSnapshot)->Vec3{

    Vec3{

        x: node.position.x * 400.0,
        y: node.mean_coherence * 900.0,
        z: node.position.y * 400.0,
    }
}



// ------------------------------------------------------------
// ENTITIES
// ------------------------------------------------------------

pub fn draw_entities(
    painter:&Painter,
    camera:&Camera,
    nodes:&[NodeSnapshot],
    center:Pos2,
    time:f32,
){

    for node in nodes {

        let base = biome_base(node);

        for (i,ent) in node.entities.iter().enumerate(){

            let i = i as f32;

            // golden distribution
            let theta = i * 2.399963;
            let r = i.cbrt() * 6.0;

            let phi = (i * 1.618033 + time*0.2).sin();

            let offset = Vec3{

                x: r * theta.cos(),
                y: r * phi,
                z: r * theta.sin(),
            };

            let pos = Vec3{

                x: base.x + offset.x,
                y: base.y + offset.y,
                z: base.z + offset.z,
            };

            let screen = camera.world_to_screen(pos,center);

            let color = Color32::from_rgb(

                (255.0 * (1.0 - ent.coherence)) as u8,
                (255.0 * ent.coherence) as u8,
                200,
            );

            painter.circle_filled(screen,2.0,color);
        }
    }
}



// ------------------------------------------------------------
// ENTITY POSITION HELPER
// ------------------------------------------------------------

fn entity_position(
    node:&NodeSnapshot,
    index:usize,
    time:f32,
)->Vec3{

    let base = biome_base(node);

    let i = index as f32;

    let theta = i * 2.399963;

    let r = i.cbrt() * 6.0;

    let phi = (i * 1.618033 + time*0.2).sin();

    let offset = Vec3{

        x: r * theta.cos(),
        y: r * phi,
        z: r * theta.sin(),
    };

    Vec3{

        x: base.x + offset.x,
        y: base.y + offset.y,
        z: base.z + offset.z,
    }
}



// ------------------------------------------------------------
// RELATIONAL FIELD (ENTITY LEVEL)
// ------------------------------------------------------------

pub fn draw_relational_field(
    painter:&Painter,
    camera:&Camera,
    nodes:&[NodeSnapshot],
    center:Pos2,
    time:f32,
){

    const MAX_DIST:f32 = 120.0;

    for node_a in nodes {

        for node_b in nodes {

            for (ia,a) in node_a.entities.iter().enumerate(){

                for (ib,b) in node_b.entities.iter().enumerate(){

                    let pa = entity_position(node_a,ia,time);
                    let pb = entity_position(node_b,ib,time);

                    let dx = pa.x - pb.x;
                    let dy = pa.y - pb.y;
                    let dz = pa.z - pb.z;

                    let dist = (dx*dx + dy*dy + dz*dz).sqrt();

                    if dist > MAX_DIST {
                        continue;
                    }

                    let spatial = 1.0/(1.0 + dist*0.05);

                    let coherence =
                        1.0 - (a.coherence - b.coherence).abs();

                    let strength =
                        (spatial * coherence * coherence).clamp(0.0,1.0);

                    if strength < 0.15 {
                        continue;
                    }

                    let sa = camera.world_to_screen(pa,center);
                    let sb = camera.world_to_screen(pb,center);

                    let alpha = (strength * 180.0) as u8;

                    let width = 0.4 + strength * 1.5;

                    // gradient
                    let color = if a.coherence > b.coherence {

                        Color32::from_rgba_unmultiplied(
                            255,
                            120,
                            180,
                            alpha
                        )

                    } else {

                        Color32::from_rgba_unmultiplied(
                            120,
                            180,
                            255,
                            alpha
                        )

                    };

                    painter.line_segment([sa,sb],(width,color));
                }
            }
        }
    }
}