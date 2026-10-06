use crate::entity::Entity;
use crate::world::World;

pub struct Simulation {
    pub world: World,
    pub entities: Vec<Entity>,
    pub time: f64,
}

impl Simulation {
    pub fn new(entity_count: usize) -> Self {
        let mut entities = Vec::with_capacity(entity_count);
        for _ in 0..entity_count {
            entities.push(Entity::new());
        }

        Self {
            world: World::new(),
            entities,
            time: 0.0,
        }
    }

    pub fn tick(&mut self, dt: f64) {
        self.time += dt;

        // 1. Verden utvikler seg
        self.world.tick(dt);

        // 2. Entiteter lever i verden
        for entity in &mut self.entities {
            entity.tick(&self.world, dt);
        }

        // 3. Kollektiv feedback tilbake til verden
        self.apply_collective_feedback();
    }

    fn apply_collective_feedback(&mut self) {
        if self.entities.is_empty() {
            return;
        }

        let mut avg_coherence = 0.0;
        let mut avg_entropy = 0.0;

        for e in &self.entities {
            avg_coherence += e.coherence;
            avg_entropy += e.entropy;
        }

        avg_coherence /= self.entities.len() as f64;
        avg_entropy /= self.entities.len() as f64;

        self.world.global_coherence =
            clamp(self.world.global_coherence * 0.97 + avg_coherence * 0.03);

        self.world.global_entropy =
            clamp(self.world.global_entropy * 0.97 + avg_entropy * 0.03);
    }
}

fn clamp(x: f64) -> f64 {
    x.max(0.0).min(1.0)
}
