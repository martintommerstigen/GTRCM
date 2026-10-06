//entity.rs
use rand::Rng;
use uuid::Uuid;
use crate::math::clamp;
use crate::types::Vec3;

#[derive(Clone, Debug)]
pub struct Entity {
    pub id: Uuid,
    pub pos: Vec3, // 3D-posisjon for Hugin/GTRCM
    pub coherence: f64,
    pub energy: f64,
    pub prev_c: f64,
}

impl Entity {

    pub fn new(c: f64, e: f64) -> Self {

        let mut rng = rand::thread_rng();

        Self {

            id: Uuid::new_v4(),

            // Startposisjon med liten 3D-spredning
            pos: Vec3::new(
                rng.gen_range(-10.0..10.0),
                rng.gen_range(-5.0..5.0),   // <-- viktig: ikke 0 lenger
                rng.gen_range(-10.0..10.0),
            ),

            coherence: c,
            energy: e,
            prev_c: c,
        }
    }

    pub fn tick_local(
        &mut self,
        ambient_c: f64,
        entropy: f64,
        flux: f64,
        energy_leak: f64,
        dt: f64,
    ) {

        let mut rng = rand::thread_rng();

        // ------------------------------------------------
        // COHERENCE DYNAMICS
        // ------------------------------------------------

        let c = (self.coherence - 0.5) * 2.0;
        let ac = (ambient_c - 0.5) * 2.0;

        let alpha = 1.0 + flux;
       let noise =
            entropy * rng.gen_range(-0.1..0.1)
         + rng.gen_range(-0.02..0.02);

        let reaction = alpha * c - c.powi(3);
        let diffusion = 0.15 * (ac - c);

        let dc = (reaction + diffusion + noise) * dt;

        let c_new = clamp(c + dc, -1.0, 1.0);

        self.prev_c = self.coherence;
        self.coherence = (c_new / 2.0) + 0.5;

        // ------------------------------------------------
        // ENERGY DYNAMICS
        // ------------------------------------------------

        let res = 1.0 - (self.coherence - ambient_c).abs();

        self.energy =
            (self.energy + res * 0.01 - energy_leak * 0.01)
                .max(0.0);

        // ------------------------------------------------
        // 3D BROWNSK BEVEGELSE
        // ------------------------------------------------

        let speed =
            (self.energy as f32 * 5.0).max(0.1);

        // XZ-bevegelse (som før)

        self.pos.x +=
            rng.gen_range(-speed..speed) * dt as f32;

        self.pos.z +=
            rng.gen_range(-speed..speed) * dt as f32;

        // NYTT:
        // svak vertikal diffusjon

        let vertical =
            rng.gen_range(-speed..speed) * 0.2;

        self.pos.y +=
            vertical * dt as f32;

        // ------------------------------------------------
        // VERTIKAL STABILISERING
        // ------------------------------------------------
        // hindrer at systemet flyr til uendelig

        self.pos.y *= 0.995;

        self.pos.y =
            self.pos.y.clamp(-2000.0, 2000.0);
    }
}
