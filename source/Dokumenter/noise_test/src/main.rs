use rand::Rng;

const N: usize = 64;
const STEPS: usize = 5000;

const ALPHA: f32 = 0.2;
const BETA: f32 = 0.15;
const GAMMA: f32 = 0.1;

const RADIUS: f32 = 3.0;
const NOISE: f32 = 0.01;

#[derive(Clone, Copy, Debug)]
struct Tensor {
    x: f32,
    y: f32,
    z: f32,
}

impl Tensor {
    fn random<R: Rng>(rng: &mut R) -> Self {
        Self {
            x: rng.gen_range(-1.0..1.0),
            y: rng.gen_range(-1.0..1.0),
            z: rng.gen_range(-1.0..1.0),
        }
        .normalized()
    }

    fn add(self, other: Self) -> Self {
        Self {
            x: self.x + other.x,
            y: self.y + other.y,
            z: self.z + other.z,
        }
    }

    fn sub(self, other: Self) -> Self {
        Self {
            x: self.x - other.x,
            y: self.y - other.y,
            z: self.z - other.z,
        }
    }

    fn scale(self, s: f32) -> Self {
        Self {
            x: self.x * s,
            y: self.y * s,
            z: self.z * s,
        }
    }

    fn dot(self, other: Self) -> f32 {
        self.x * other.x + self.y * other.y + self.z * other.z
    }

    fn norm(self) -> f32 {
        (self.dot(self)).sqrt()
    }

    fn normalized(self) -> Self {
        let n = self.norm().max(1e-6);
        self.scale(1.0 / n)
    }
}

#[derive(Clone, Copy)]
struct Node {
    t: Tensor,
    pos: [f32; 3],
}

// ekte romlig kobling
fn coupling(a: &Node, b: &Node) -> f32 {
    let dx = a.pos[0] - b.pos[0];
    let dy = a.pos[1] - b.pos[1];
    let dz = a.pos[2] - b.pos[2];

    let d2 = dx * dx + dy * dy + dz * dz;

    if d2 > RADIUS * RADIUS {
        return 0.0;
    }

    (-0.5 * d2).exp()
}

fn main() {
    let mut rng = rand::thread_rng();

    let mut field: Vec<Node> = (0..N)
        .map(|_| Node {
            t: Tensor::random(&mut rng),
            pos: [
                rng.gen_range(0.0..10.0),
                rng.gen_range(0.0..10.0),
                rng.gen_range(0.0..10.0),
            ],
        })
        .collect();

    for step in 0..STEPS {
        let mut next = field.clone();

        for i in 0..N {
            let mut interaction = Tensor { x: 0.0, y: 0.0, z: 0.0 };

            let mut coherence_sum: f32 = 0.0;
            let mut count: f32 = 0.0;

            for j in 0..N {
                if i == j {
                    continue;
                }

                let base_k = coupling(&field[i], &field[j]);
                if base_k == 0.0 {
                    continue;
                }

                // forskjell driver dynamikk
                let diff = field[j].t.sub(field[i].t);
                let diff_norm = diff.norm();

                // 🔥 gradient-basert kobling
                let k = base_k * (diff_norm / (1.0 + diff_norm));

                interaction = interaction.add(diff.scale(k));

                // lokal koherens (kun observasjon / dissipasjon)
                let cij = field[i].t.dot(field[j].t);
                coherence_sum += cij;
                count += 1.0;
            }

            let c_i = if count > 0.0 {
                coherence_sum / count
            } else {
                0.0
            };

            // -------- dynamikk --------

            let interaction_term = interaction.scale(ALPHA);

            let decay_term = field[i].t.scale(BETA * (1.0 - c_i.max(0.0)));

            let mut updated = field[i]
                .t
                .add(interaction_term)
                .sub(decay_term);

            // 🔥 metning (hindrer runaway + global collapse)
            let norm = updated.norm();
            let saturation = 1.0 / (1.0 + GAMMA * norm * norm);
            updated = updated.scale(saturation);

            // liten støy
            let noise = Tensor {
                x: rng.gen_range(-NOISE..NOISE),
                y: rng.gen_range(-NOISE..NOISE),
                z: rng.gen_range(-NOISE..NOISE),
            };

            updated = updated.add(noise).normalized();

            next[i].t = updated;
        }

        field = next;

        // -------- observasjon --------

        if step % 200 == 0 {
            let mut total: f32 = 0.0;
            let mut count: f32 = 0.0;

            for i in 0..N {
                for j in (i + 1)..N {
                    total += field[i].t.dot(field[j].t);
                    count += 1.0;
                }
            }

            let coherence = total / count.max(1.0);

            println!("step: {} | coherence: {:.4}", step, coherence);
        }
    }
}