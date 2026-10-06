// src/kernel.wgsl

struct Entity {
    pos: vec3<f32>,
    coherence: f32,
    velocity: vec3<f32>,
    energy: f32,
};

struct SimParams {
    dt: f32,
    ambient_c: f32,
    flux: f32,
    entropy: f32,
};

@group(0) @binding(0) var<storage, read_write> entities: array<Entity>;
@group(0) @binding(1) var<uniform> params: SimParams;

@compute @workgroup_size(64)
fn main(@builtin(global_invocation_id) global_id: vec3<u32>) {
    let i = global_id.x;
    if (i >= arrayLength(&entities)) { return; }

    var e = entities[i];

    // GTRCM Reaksjon-Diffusjon (fra entity.rs)
    let c = (e.coherence - 0.5) * 2.0;
    let ac = (params.ambient_c - 0.5) * 2.0;
    
    let alpha = 1.0 + params.flux;
    let reaction = alpha * c - (c * c * c);
    let diffusion = 0.15 * (ac - c);
    
    // Legg til litt entropisk støy (forenklet for GPU)
    let noise = params.entropy * (f32(i % 100u) / 50.0 - 1.0) * 0.05;

    let dc = (reaction + diffusion + noise) * params.dt;
    e.coherence = clamp(((c + dc) / 2.0) + 0.5, 0.0, 1.0);

    // Oppdater energi basert på resonans
    let res = 1.0 - abs(e.coherence - params.ambient_c);
    e.energy = max(0.0, e.energy + (res * 0.001) - 0.0005);

    // Enkel fysikk-integrasjon
    e.pos = e.pos + e.velocity * params.dt;

    entities[i] = e;
}