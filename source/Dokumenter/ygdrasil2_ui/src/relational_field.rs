use eframe::egui::{Color32, Painter, Pos2};

use crate::camera::Camera;
use crate::world_snapshot::NodeSnapshot;

fn relation_strength(a: &NodeSnapshot, b: &NodeSnapshot) -> f32 {
    let dx = a.position.x - b.position.x;
    let dy = a.position.y - b.position.y;
    let dist = (dx * dx + dy * dy).sqrt().max(0.0001);

    let coherence_diff = (a.mean_coherence - b.mean_coherence).abs();
    let coherence_factor: f32 = 1.0 - coherence_diff.clamp(0.0, 1.0);

    let spatial_factor: f32 = (1.0f32 / (1.0f32 + dist * 0.5)).clamp(0.0, 1.0);

    (coherence_factor * spatial_factor).clamp(0.0, 1.0)
}

pub fn draw_relational_field(
    painter: &Painter,
    camera: &Camera,
    nodes: &[NodeSnapshot],
    screen_center: Pos2,
) {
    let n = nodes.len();

    for i in 0..n {
        for j in (i + 1)..n {
            let a = &nodes[i];
            let b = &nodes[j];

            let strength = relation_strength(a, b);
            if strength < 0.05 {
                continue;
            }

            let a_screen = camera.world_to_screen(a.position, screen_center);
            let b_screen = camera.world_to_screen(b.position, screen_center);

            let alpha = (strength * 120.0) as u8;
            let color = Color32::from_rgba_unmultiplied(200, 120, 255, alpha);
            let width = 1.0 + strength * 3.0;

            painter.line_segment([a_screen, b_screen], (width, color));
        }
    }
}