pub struct FieldLayout;

impl FieldLayout {

    pub fn embed(id: u128, values: &[f32]) -> [f32; 3] {

        // -----------------------------
        // GTRCM dimensjoner
        // -----------------------------

        let coherence  = values[0];
        let activity   = values[1];
        let tension    = values[2];
        let entropy    = values[3];
        let complexity = values[4];
        let plasticity = values[5];

        // -----------------------------
        // NORMALISERING
        // -----------------------------

        let a = activity   - 0.5;
        let t = tension    - 0.5;
        let e = entropy    - 0.5;
        let c = complexity - 0.5;
        let p = plasticity - 0.5;
        let h = coherence  - 0.5;

        // -----------------------------
        // ORTOGONAL PROJECTION
        // -----------------------------

        let mut x =
            1.4*a +
            0.8*t -
            0.6*c +
            0.4*p;

        let mut y =
            1.3*c +
            0.9*e -
            0.5*a +
            0.3*h;

        let mut z =
            1.5*h +
            0.7*p -
            0.4*t +
            0.3*e;

        // romskala
        x *= 400.0;
        y *= 400.0;
        z *= 400.0;

        // -----------------------------
        // RELATIONAL CURVATURE
        // -----------------------------

        let curvature =
            coherence / (activity + 0.02);

        let warp =
            curvature
                .sqrt()
                .clamp(0.7, 1.8);

        x *= warp;
        y *= warp;
        z *= warp;

        // -----------------------------
        // DETERMINISTISK JITTER
        // -----------------------------

        let seed = id as f32 * 0.0000001;

        x += (seed.sin() * 0.7) * 50.0;
        y += (seed.cos() * 0.9) * 50.0;
        z += (seed.sin() * 0.5 + seed.cos() * 0.4) * 50.0;

        // -----------------------------
        // ENERGI → RADIUS
        // -----------------------------

        let radius =
            300.0 +
            activity * 600.0 +
            plasticity * 400.0 +
            entropy * 300.0;

        let r =
            (x*x + y*y + z*z).sqrt() + 0.0001;

        let scale = radius / r;

        x *= scale;
        y *= scale;
        z *= scale;

        // -----------------------------
        // SOFT WORLD BOUNDARY
        // -----------------------------

        let r2 = x*x + y*y + z*z;

        let max_r = 2000.0;

        if r2 > max_r * max_r {

            let r = r2.sqrt();
            let scale = max_r / r;

            x *= scale;
            y *= scale;
            z *= scale;
        }

        [x, y, z]
    }
}
