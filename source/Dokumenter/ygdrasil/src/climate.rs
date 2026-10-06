//climate.rs

use crate::math::clamp;

pub struct Climate {
    pub time: f64,
    pub season_phase: f64,
    pub resource_flux: f64,
    pub entropy_base: f64,
}

impl Climate {
    pub fn new() -> Self {
        Self {
            time: 0.0,
            season_phase: 0.0,
            resource_flux: 1.0,
            entropy_base: 0.1,
        }
    }

    pub fn tick(&mut self, dt: f64) {
        self.time += dt;

        // Lang sesongoscillasjon
        self.season_phase = (self.time * 0.002).sin() * 0.5 + 0.5;

        // Flux varierer kraftig mellom "vinter" og "sommer"
        self.resource_flux = clamp(0.4 + self.season_phase * 1.4, 0.2, 1.8);

        // Mer kaos i overgangsperioder
        self.entropy_base =
            clamp(0.03 + (1.0 - self.season_phase) * 0.15, 0.01, 0.2);
    }
}