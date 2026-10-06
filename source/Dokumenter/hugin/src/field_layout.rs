use crate::camera::Vec3;

pub struct FieldLayout;

impl FieldLayout {
    // ------------------------------------------------
    // GTRCM: Relational Curvature Embedding (R6 -> R3)
    // ------------------------------------------------
    pub fn embed(values: &[f32]) -> Vec3 {
        let c = values[0]; // Global Coherence
        let a = values[1]; // Activity
        let t = values[2]; // Tension
        let e = values[3]; // Entropy
        let k = values[4]; // Complexity
        let p = values[5]; // Plasticity

        // Basis-projeksjon
        let x = a - p;
        let y = t - e;
        let z = k - a;

        // Relasjonell Krumning: Forholdet mellom struktur og støy
        // SAFEGUARD: max(0.0) hindrer NaN hvis c er negativ
        let curvature = c / (e + 0.01);
        let warp = curvature.max(0.0).sqrt().clamp(0.2, 5.0);

        let norm = (x*x + y*y + z*z).sqrt().max(0.001);
        
        let dir = Vec3::new(x / norm, y / norm, z / norm);
        
        // Base-radius kombinert med warp-effekten skaper dynamiske "gravitasjonsgrop"
        let radius = 2000.0 + (4000.0 * warp);

        dir * radius
    }
}