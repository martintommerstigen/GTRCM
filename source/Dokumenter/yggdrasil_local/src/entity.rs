use uuid::Uuid;
use rand::Rng;

#[derive(Clone)]
pub struct Entity {
    pub id: Uuid,
    pub coherence: f64,
    pub energy: f64,
}

impl Entity {

    pub fn new(coh: f64, energy: f64) -> Self {
        Self {
            id: Uuid::new_v4(),
            coherence: coh,
            energy,
        }
    }

    pub fn tick(
        &mut self,
        ambient: f64,
        flux_share: f64,
        entropy: f64,
        dt: f64,
    ) {

        // resonans mot feltet
        let resonance = 1.0 - (self.coherence - ambient).abs();

        // energi kommer fra delt flux
        let income = flux_share * self.coherence * resonance;

        // entropitap
        let entropy_loss = self.energy * entropy;

        self.energy += (income - entropy_loss) * dt;

        // koherens driver sakte mot feltet
        let drift = (ambient - self.coherence) * 0.02;
        self.coherence += drift * dt;

        self.coherence = self.coherence.clamp(0.0, 1.0);
    }

    pub fn alive(&self) -> bool {
        self.energy > 0.0
    }

    pub fn can_reproduce(&self) -> bool {
        self.energy > 10.0 && self.coherence > 0.55
    }

    pub fn reproduce(&mut self) -> Self {

        // reproduksjon koster energi
        self.energy -= 6.0;

        let mut rng = rand::thread_rng();

        let mut child = self.clone();
        child.id = Uuid::new_v4();

        // mutasjon
        child.coherence += rng.gen_range(-0.05..0.05);
        child.coherence = child.coherence.clamp(0.0, 1.0);

        child.energy = 4.0;

        child
    }
}