// src/field_layout.rs

pub struct FieldLayout;

impl FieldLayout {
    pub fn embed(id: u128, values: &[f32]) -> [f32; 3] {
        let coherence = values[0];
        let energy = values[1];
        
        // Simulatoren bruker tanh() for posisjonene
        let sim_x = values[2];
        let sim_y = values[3];
        let sim_z = values[4];

        // THE SINGULARITY BREAKER:
        // Hvis en node sendes uten fysiske koordinater, spre den i en sfære!
        if sim_x.abs() < 0.001 && sim_y.abs() < 0.001 && sim_z.abs() < 0.001 {
            let scatter_x = (((id % 11) as f32) - 5.0) * 80.0;
            let scatter_y = (((id % 13) as f32) - 6.0) * 80.0;
            let scatter_z = (((id % 17) as f32) - 8.0) * 80.0;
            return [scatter_x, scatter_y, scatter_z];
        }

        // Skalerer opp universet
        let base_x = sim_x * 4000.0;
        let base_y = sim_y * 4000.0;
        let base_z = sim_z * 4000.0;

        // GTRCM Krumning
        let curvature = coherence / (energy + 0.01);
        let warp = curvature.max(0.0).sqrt().clamp(0.5, 3.0);

        [
            base_x * warp, 
            base_y * warp, 
            base_z * warp
        ]
    }
}