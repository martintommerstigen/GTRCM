//gpu_field.wgsl

////////////////////////////////////////////////////////////////////////
// DATA STRUCTURES (16-byte aligned)
////////////////////////////////////////////////////////////////////////

struct Entity {
    pos: vec4<f32>,
    vel: vec4<f32>,
    params: vec4<f32>, // mass, coherence, tension, pad
}

struct Force {
    f: vec4<f32>,
}

struct ScreenNode {
    pos: vec2<f32>,
    scale: f32,
    coherence: f32,
}

struct Link {
    a: vec4<f32>,
    b: vec4<f32>,
    strength: f32,
    _pad: vec3<f32>,
}

struct Camera {
    pos: vec4<f32>,
    forward: vec4<f32>,
    right: vec4<f32>,
    up: vec4<f32>,
}

struct LinkCounter {
    value: atomic<u32>,
}

////////////////////////////////////////////////////////////////////////
// BUFFERS
////////////////////////////////////////////////////////////////////////

@group(0) @binding(0)
var<storage, read_write> entities: array<Entity>;

@group(0) @binding(1)
var<storage, read_write> forces: array<Force>;

@group(0) @binding(2)
var<storage, read_write> screen_nodes: array<ScreenNode>;

@group(0) @binding(3)
var<storage, read_write> links: array<Link>;

@group(0) @binding(4)
var<uniform> camera: Camera;

@group(0) @binding(5)
var<storage, read_write> link_count: LinkCounter;

////////////////////////////////////////////////////////////////////////
// CONSTANTS
////////////////////////////////////////////////////////////////////////

const G: f32 = 120.0;
const SPRING_K: f32 = 0.08;
const REST_LEN: f32 = 60.0;

////////////////////////////////////////////////////////////////////////
// PASS 1 — FORCE COMPUTATION
////////////////////////////////////////////////////////////////////////

@compute @workgroup_size(64)
fn compute_forces(@builtin(global_invocation_id) id: vec3<u32>) {

    let i = id.x;

    if (i >= arrayLength(&entities)) {
        return;
    }

    let a = entities[i];

    let a_pos = a.pos.xyz;
    let a_mass = a.params.x;
    let a_coh = a.params.y;
    let a_ten = a.params.z;

    var force: vec3<f32> = vec3<f32>(0.0);

    for (var j: u32 = 0u; j < arrayLength(&entities); j = j + 1u) {

        if (i == j) { continue; }

        let b = entities[j];

        let dir = b.pos.xyz - a_pos;
        let dist_sq = dot(dir, dir) + 1.0;

        if (dist_sq > 400000.0) { continue; }

        let dist = sqrt(dist_sq);

        let b_mass = b.params.x;
        let b_coh = b.params.y;
        let b_ten = b.params.z;

        var f = G * (a_mass * b_mass) / dist_sq;

        let phase = abs(a_coh - b_coh);
        let phase_lock = 1.0 / (1.0 + phase * phase * 8.0);

        f = f * phase_lock;

        if (dist_sq < 250000.0) {

            let mutual_c = sqrt(a_coh * b_coh);
            let mutual_t = sqrt(a_ten * b_ten);

            if (mutual_c > 0.3 && mutual_t > 0.05) {

                let displacement = dist - REST_LEN;
                let spring = displacement * SPRING_K * mutual_c * phase_lock;

                f = f + spring;
            }
        }

        force = force + normalize(dir) * f;
    }

    forces[i].f = vec4<f32>(force, 0.0);
}

////////////////////////////////////////////////////////////////////////
// PASS 2 — INTEGRATION (FIXED FOR WGSL)
////////////////////////////////////////////////////////////////////////

@compute @workgroup_size(64)
fn integrate(@builtin(global_invocation_id) id: vec3<u32>) {

    let i = id.x;

    if (i >= arrayLength(&entities)) {
        return;
    }

    var e = entities[i];

    let force = forces[i].f.xyz;
    let mass = e.params.x;

    let accel = force / mass;

    var vel = e.vel.xyz;
    vel = (vel + accel * 0.016) * 0.98;

    var pos = e.pos.xyz;
    pos = pos + vel * 0.016;

    e.vel = vec4<f32>(vel, 0.0);
    e.pos = vec4<f32>(pos, 0.0);

    entities[i] = e;
}

////////////////////////////////////////////////////////////////////////
// PASS 3 — RELATIONAL WEB
////////////////////////////////////////////////////////////////////////

@compute @workgroup_size(64)
fn build_web(@builtin(global_invocation_id) id: vec3<u32>) {

    let i = id.x;

    if (i >= arrayLength(&entities)) {
        return;
    }

    let a = entities[i];

    for (var j: u32 = i + 1u; j < arrayLength(&entities); j = j + 1u) {

        let b = entities[j];

        let diff = abs(a.params.y - b.params.y);

        if (diff < 0.1) {

            let idx = atomicAdd(&link_count.value, 1u);

            if (idx < arrayLength(&links)) {

                links[idx].a = a.pos;
                links[idx].b = b.pos;
                links[idx].strength = 1.0 - diff;
            }
        }
    }
}

////////////////////////////////////////////////////////////////////////
// PASS 4 — SCREEN PROJECTION
////////////////////////////////////////////////////////////////////////

@compute @workgroup_size(64)
fn project_nodes(@builtin(global_invocation_id) id: vec3<u32>) {

    let i = id.x;

    if (i >= arrayLength(&entities)) {
        return;
    }

    let e = entities[i];

    let v = e.pos.xyz - camera.pos.xyz;
    let depth = dot(v, camera.forward.xyz);

    if (depth > -1.0) {
        screen_nodes[i].scale = -1.0;
        return;
    }

    let dist = -depth;
    let scale = 1000.0 / dist;

    let x_off = dot(v, camera.right.xyz) * scale;
    let y_off = dot(v, camera.up.xyz) * scale;

    screen_nodes[i].pos = vec2<f32>(x_off, -y_off);
    screen_nodes[i].scale = scale;
    screen_nodes[i].coherence = e.params.y;
}