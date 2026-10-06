//use rand::Rng;

//#[derive(Debug, Clone)]
//pub struct WorldState {
//    pub time: f64,
//    pub global_entropy: f64,
//    pub global_coherence: f64,
//    pub disturbance_field: f64,
//    pub resource_flux: f64,
//}

//impl WorldState {
//    pub fn new() -> Self {
//        Self {
//            time: 0.0,
//            global_entropy: 0.5,
//            global_coherence: 0.5,
//            disturbance_field: 0.0,
//            resource_flux: 0.5,
//        }
//    }
//
//    pub fn tick(&mut self, dt: f64) {
//        self.time += dt;
//
//        let mut rng = rand::thread_rng();
//
//        // Langsom klimadynamikk (epoker / sesonger)
//        let seasonal = (self.time * 0.01).sin() * 0.1;
//        let noise: f64 = rng.gen_range(-0.02..0.02);
//
//        self.global_entropy = clamp(self.global_entropy + seasonal + noise);
//        self.global_coherence = clamp(1.0 - self.global_entropy);
//
//        // Forstyrrelsesfelt (stormer, kriser, uro)
//        let disturbance_noise: f64 = rng.gen_range(-0.01..0.01);
//        self.disturbance_field =
//            clamp_signed(self.disturbance_field * 0.98 + disturbance_noise);
//
//        // Ressursflyt: høy når det er struktur + litt variasjon
//        let gradient = self.global_coherence * (1.0 - self.global_entropy);
//        self.resource_flux = clamp(0.5 * gradient + 0.5 * self.global_coherence);
//    }
//}

//fn clamp(x: f64) -> f64 {
//    x.max(0.0).min(1.0)
//}

//fn clamp_signed(x: f64) -> f64 {
//    x.max(-1.0).min(1.0)
//}
