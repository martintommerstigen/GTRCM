struct Entity { pos: vec4<f32>, vel: vec4<f32>, params: vec4<f32>, target_pos: vec4<f32> }
struct Input { target_pos: vec4<f32>, params: vec4<f32> }
struct Force { f: vec4<f32> }
struct ScreenNode { pos: vec2<f32>, scale: f32, coherence: f32 }

// FIKS 1: Knuser Maneten! Vi splitter vec3 opp i individuelle f32 for å tvinge 
// WGSL til å pakke minnet eksakt til 48 bytes, som matcher Rust perfekt.
struct Link { 
    a: vec4<f32>, 
    b: vec4<f32>, 
    strength: f32, 
    pad1: f32, 
    pad2: f32, 
    pad3: f32 
}

struct Camera { pos: vec4<f32>, forward: vec4<f32>, right: vec4<f32>, up: vec4<f32>, time_data: vec4<f32> }
struct IndirectDraw { vertex_count: u32, instance_count: atomic<u32>, first_vertex: u32, first_instance: u32 }

@group(0) @binding(0) var<storage, read_write> entities: array<Entity>;
@group(0) @binding(1) var<storage, read> inputs: array<Input>;
@group(0) @binding(2) var<storage, read_write> forces: array<Force>;
@group(0) @binding(3) var<storage, read_write> screen_nodes: array<ScreenNode>;
@group(0) @binding(4) var<storage, read_write> links: array<Link>;
@group(0) @binding(5) var<uniform> camera: Camera;
@group(0) @binding(6) var<storage, read_write> draw_cmd: IndirectDraw;

const G: f32 = 120.0;
const SPRING_K: f32 = 0.08;
const REST_LEN: f32 = 60.0;

fn environment_field(p: vec3<f32>, t: f32) -> vec3<f32> {
    let drift = vec3<f32>(sin(t * 0.05), cos(t * 0.04), sin(t * 0.03)) * 300.0;
    let q = p + drift;
    let wave = sin(q.x * 0.002 + t * 0.2) + sin(q.y * 0.002 - t * 0.15) + sin(q.z * 0.002 + t * 0.1);
    let grad = vec3<f32>(cos(q.x * 0.002 + t * 0.2), cos(q.y * 0.002 - t * 0.15), cos(q.z * 0.002 + t * 0.1));
    let g = grad * wave;
    return normalize(g) * length(g) * 30.0;
}

@compute @workgroup_size(64)
fn compute_forces(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities) || i >= arrayLength(&inputs)) { return; }

    var a = entities[i];
    let input = inputs[i];

    if (a.params.x < 0.01 && input.params.x > 0.01) {
        a.pos = input.target_pos;
        a.vel = vec4<f32>(0.0);
    }
    
    a.params = input.params;
    a.target_pos = input.target_pos;
    entities[i] = a;

    if (a.params.x < 0.01) { return; } 

    let target_dir = a.target_pos.xyz - a.pos.xyz;
    let env_force = environment_field(a.pos.xyz, camera.time_data.x);
    var force: vec3<f32> = (target_dir * a.params.z * 0.5) + env_force;

    for (var j: u32 = 0u; j < arrayLength(&entities); j = j + 1u) {
        if (i == j) { continue; }
        
        let b = entities[j];
        if (b.params.x < 0.01) { continue; }

        let dir = b.pos.xyz - a.pos.xyz;
        
        // Gravity Softening for å hindre uendelig tyngdekraft og singularitet-eksplosjoner
        let dist_sq = dot(dir, dir) + 500.0; 
        
        if (dist_sq > 400000.0) { continue; }

        let dist = sqrt(dist_sq);
        let norm_dir = dir / dist;

        let raw_diff = abs(a.params.y - b.params.y);
        let phase_diff = min(raw_diff, 1.0 - raw_diff) * 6.28318;
        
        let alpha = 0.6; 
        let radial_lock = cos(phase_diff);       
        let tangential_force = sin(phase_diff - alpha);  

        var f_radial = G * (a.params.x * b.params.x) / dist_sq;

        if (dist_sq < 250000.0) {
            let mutual_c = sqrt(a.params.y * b.params.y);
            let mutual_t = sqrt(a.params.z * b.params.z);
            
            if (mutual_c > 0.3) {
                let displacement = dist - REST_LEN;
                f_radial += displacement * SPRING_K * mutual_c * radial_lock;
                
                let seed = f32(i) * 0.0001;
                let axis = normalize(vec3<f32>(sin(a.params.y * 6.28318 + seed), cos(b.params.y * 6.28318 + seed * 2.0), sin((a.params.y + b.params.y) * 3.14159 + seed * 3.0)));
                let cross_p = cross(norm_dir, axis);
                if (length(cross_p) > 0.001) {
                    force += normalize(cross_p) * tangential_force * mutual_t * 25.0;
                }
            }
        }
        force += norm_dir * f_radial;
    }
    forces[i].f = vec4<f32>(force, 0.0);
}

@compute @workgroup_size(64)
fn integrate(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }

    var e = entities[i];
    if (e.params.x < 0.01) { return; }

    let accel = forces[i].f.xyz / e.params.x;
    var vel = (e.vel.xyz + accel * 0.016) * 0.98;
    vel = clamp(vel, vec3<f32>(-5000.0), vec3<f32>(5000.0));
    
    e.pos = vec4<f32>(e.pos.xyz + vel * 0.016, 0.0);
    e.vel = vec4<f32>(vel, 0.0);
    entities[i] = e;
}

@compute @workgroup_size(64)
fn build_web(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }

    let a = entities[i];
    if (a.params.x < 0.01) { return; }

    var best_strength = array<f32, 6>(0.0, 0.0, 0.0, 0.0, 0.0, 0.0);
    var best_index = array<u32, 6>(0u, 0u, 0u, 0u, 0u, 0u);

    // FIKS 1: Endret start fra (i + 1u) til (0u) slik at relasjonene ikke blir enveis-komet
    for (var j: u32 = 0u; j < arrayLength(&entities); j = j + 1u) {
        // FIKS 2: Noden kan ikke koble til seg selv
        if (i == j) { continue; } 

        let b = entities[j];
        if (b.params.x < 0.01) { continue; }

        let dir = b.pos.xyz - a.pos.xyz;
        let dist_sq = dot(dir, dir);
        if (dist_sq > 250000.0) { continue; }
        
        let phase_diff = min(abs(a.params.y - b.params.y), 1.0 - abs(a.params.y - b.params.y));
        let str = (1.0 - phase_diff) * sqrt(a.params.z * b.params.z) * clamp(1.0 - sqrt(dist_sq) / 800.0, 0.0, 1.0);

        if (str > 0.05) { 
            var w = 0u;
            for (var k: u32 = 1u; k < 6u; k = k + 1u) { 
                if (best_strength[k] < best_strength[w]) { w = k; } 
            }
            if (str > best_strength[w]) { 
                best_strength[w] = str; 
                best_index[w] = j; 
            }
        }
    }

    // MANGLENDE DEL: Dette skriver de 6 beste relasjonene til bufferet slik at renderer kan tegne dem
    for (var k: u32 = 0u; k < 6u; k = k + 1u) {
        if (best_strength[k] > 0.0) {
            let current = atomicLoad(&draw_cmd.instance_count);
            if (current < arrayLength(&links)) {
                let idx = atomicAdd(&draw_cmd.instance_count, 1u);
                if (idx < arrayLength(&links)) {
                    links[idx].a = a.pos;
                    links[idx].b = entities[best_index[k]].pos;
                    links[idx].strength = best_strength[k]; 
                } else { 
                    atomicSub(&draw_cmd.instance_count, 1u); 
                }
            }
        }
    }
}

@compute @workgroup_size(64)
fn project_nodes(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }

    let e = entities[i];
    if (e.params.x < 0.01) { screen_nodes[i].scale = -1.0; return; }

    let v = e.pos.xyz - camera.pos.xyz;
    let depth = dot(v, camera.forward.xyz);

    if (depth < 1.0) { screen_nodes[i].scale = -1.0; return; }

    let scale = 1000.0 / depth;
    screen_nodes[i].pos = vec2<f32>(dot(v, camera.right.xyz) * scale, dot(v, camera.up.xyz) * scale);
    screen_nodes[i].scale = scale;
    screen_nodes[i].coherence = e.params.y;
}

struct VSOut { @builtin(position) clip_pos: vec4<f32>, @location(0) color: vec4<f32>, @location(1) uv: vec2<f32> };

@vertex
fn vs_main(@builtin(vertex_index) v_idx: u32, @location(0) pos: vec2<f32>, @location(1) scale: f32, @location(2) coh: f32) -> VSOut {
    var p_arr = array<vec2<f32>, 4>(vec2<f32>(-1.0, -1.0), vec2<f32>( 1.0, -1.0), vec2<f32>(-1.0,  1.0), vec2<f32>( 1.0,  1.0));
    var out: VSOut;
    if (scale < 0.0) { out.clip_pos = vec4<f32>(2.0, 2.0, 2.0, 1.0); return out; }

    let p = p_arr[v_idx];
    let radius = max(1.0, scale) / 150.0; 
    out.clip_pos = vec4<f32>(pos.x / 1000.0 + p.x * radius, pos.y / 1000.0 + p.y * radius, 0.0, 1.0);
    out.uv = p;
    out.color = vec4<f32>(clamp(coh * 2.0, 0.0, 1.0), clamp(0.4 + scale * 0.1, 0.0, 1.0), 1.0, 1.0);
    return out;
}

@fragment
fn fs_main(in: VSOut) -> @location(0) vec4<f32> {
    let dist = length(in.uv);
    if (dist > 1.0) { discard; }
    let alpha = 1.0 - dist;
    return vec4<f32>(in.color.rgb * alpha, alpha);
}

struct WebOut { @builtin(position) clip_pos: vec4<f32>, @location(0) color: vec4<f32> };

@vertex
fn vs_line_main(@builtin(vertex_index) v_idx: u32, @location(3) a: vec4<f32>, @location(4) b: vec4<f32>, @location(5) str: f32) -> WebOut {
    var out: WebOut;
    let depth_a = dot(a.xyz - camera.pos.xyz, camera.forward.xyz);
    let depth_b = dot(b.xyz - camera.pos.xyz, camera.forward.xyz);

    if (depth_a < 5.0 || depth_b < 5.0) { out.clip_pos = vec4<f32>(2.0, 2.0, 2.0, 1.0); return out; }

    var world_pos = a.xyz;
    if (v_idx != 0u) { world_pos = b.xyz; }

    let v = world_pos - camera.pos.xyz;
    let depth = dot(v, camera.forward.xyz);
    out.clip_pos = vec4<f32>(dot(v, camera.right.xyz), dot(v, camera.up.xyz), depth * 0.5, depth);
    
    let alpha = str * clamp(1.0 - depth / 8000.0, 0.0, 1.0) * 0.6;
    out.color = vec4<f32>(0.3 * alpha, 0.7 * alpha, 1.0 * alpha, alpha);
    return out;
}

@fragment
fn fs_line_main(in: WebOut) -> @location(0) vec4<f32> { return in.color; }