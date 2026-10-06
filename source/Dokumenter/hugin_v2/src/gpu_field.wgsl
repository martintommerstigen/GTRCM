////////////////////////////////////////////////////////////////////////
// DATA STRUCTURES & BUFFERS
////////////////////////////////////////////////////////////////////////

struct Entity { 
    pos: vec4<f32>, 
    vel: vec4<f32>, 
    params: vec4<f32>, 
    target_pos: vec4<f32>,
}
struct Force { f: vec4<f32>, }
struct ScreenNode { pos: vec2<f32>, scale: f32, coherence: f32, }
struct Link { a: vec4<f32>, b: vec4<f32>, strength: f32, _pad: vec3<f32>, }
struct Camera { pos: vec4<f32>, forward: vec4<f32>, right: vec4<f32>, up: vec4<f32>, }
struct IndirectDraw { vertex_count: u32, instance_count: atomic<u32>, first_vertex: u32, first_instance: u32, }

@group(0) @binding(0) var<storage, read_write> entities: array<Entity>;
@group(0) @binding(1) var<storage, read_write> forces: array<Force>;
@group(0) @binding(2) var<storage, read_write> screen_nodes: array<ScreenNode>;
@group(0) @binding(3) var<storage, read_write> links: array<Link>;
@group(0) @binding(4) var<uniform> camera: Camera;
@group(0) @binding(5) var<storage, read_write> draw_cmd: IndirectDraw;

const G: f32 = 120.0;
const SPRING_K: f32 = 0.08;
const REST_LEN: f32 = 60.0;

////////////////////////////////////////////////////////////////////////
// PASS 1 — KURAMOTO PHASE VORTICES (EKTE 3D)
////////////////////////////////////////////////////////////////////////
@compute @workgroup_size(64)
fn compute_forces(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }

    let a = entities[i];
    if (a.params.x < 0.01) { return; } 

    let target_dir = a.target_pos.xyz - a.pos.xyz;
    var force: vec3<f32> = target_dir * a.params.z * 0.5;

    for (var j: u32 = 0u; j < arrayLength(&entities); j = j + 1u) {
        if (i == j) { continue; }
        
        let b = entities[j];
        if (b.params.x < 0.01) { continue; }

        let dir = b.pos.xyz - a.pos.xyz;
        let dist_sq = dot(dir, dir) + 1.0;

        if (dist_sq > 400000.0) { continue; }

        let dist = sqrt(dist_sq);
        let norm_dir = dir / dist;

        let phase_diff = fract(a.params.y - b.params.y) * 6.28318;
        let radial_lock = cos(phase_diff);       
        let tangential_force = sin(phase_diff);  

        var f_radial = G * (a.params.x * b.params.x) / dist_sq;

        if (dist_sq < 250000.0) {
            let mutual_c = sqrt(a.params.y * b.params.y);
            let mutual_t = sqrt(a.params.z * b.params.z);
            
            if (mutual_c > 0.3 && mutual_t > 0.05) {
                let displacement = dist - REST_LEN;
                
                f_radial += displacement * SPRING_K * mutual_c * radial_lock;
                
                let axis = normalize(vec3<f32>(
                    sin(a.params.y * 6.28318),
                    cos(b.params.y * 6.28318),
                    sin((a.params.y + b.params.y) * 3.14159)
                ));
                
                let cross_p = cross(norm_dir, axis);
                
                if (length(cross_p) > 0.001) {
                    let tangent_dir = normalize(cross_p);
                    let phase_k = 25.0; 
                    let f_tangent = tangential_force * mutual_c * phase_k;
                    
                    force += tangent_dir * f_tangent;
                }
            }
        }
        force += norm_dir * f_radial;
    }
    forces[i].f = vec4<f32>(force, 0.0);
}

////////////////////////////////////////////////////////////////////////
// PASS 2 — INTEGRASJON
////////////////////////////////////////////////////////////////////////
@compute @workgroup_size(64)
fn integrate(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }

    var e = entities[i];
    let mass = e.params.x;
    
    if (mass < 0.01) { return; }

    let accel = forces[i].f.xyz / mass;
    var vel = (e.vel.xyz + accel * 0.016) * 0.98;

    vel = clamp(vel, vec3<f32>(-5000.0), vec3<f32>(5000.0));

    var pos = e.pos.xyz + vel * 0.016;

    e.vel = vec4<f32>(vel, 0.0);
    e.pos = vec4<f32>(pos, 0.0);
    entities[i] = e;
}

////////////////////////////////////////////////////////////////////////
// PASS 3 — RELATIONAL WEB (TOP-K GTRCM FILAMENTS)
////////////////////////////////////////////////////////////////////////
@compute @workgroup_size(64)
fn build_web(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }

    let a = entities[i];
    if (a.params.x < 0.01) { return; }

    // Lokal buffer for de 6 STERKESTE relasjonene
    var best_strength = array<f32, 6>(0.0, 0.0, 0.0, 0.0, 0.0, 0.0);
    var best_index = array<u32, 6>(0u, 0u, 0u, 0u, 0u, 0u);

    for (var j: u32 = i + 1u; j < arrayLength(&entities); j = j + 1u) {
        let b = entities[j];
        if (b.params.x < 0.01) { continue; }

        let dir = b.pos.xyz - a.pos.xyz;
        let dist_sq = dot(dir, dir);
        if (dist_sq > 250000.0) { continue; }
        
        let dist = sqrt(dist_sq);
        let raw_diff = abs(a.params.y - b.params.y);
        let phase_diff = min(raw_diff, 1.0 - raw_diff);
        
        let relational_strength = 
            (1.0 - phase_diff) 
            * sqrt(a.params.z * b.params.z) 
            * clamp(1.0 - dist / 800.0, 0.0, 1.0);

        if (relational_strength > 0.05) { 
            // Finn den svakeste av våre "topp 6"
            var weakest_idx: u32 = 0u;
            var weakest_val: f32 = best_strength[0];
            
            for (var k: u32 = 1u; k < 6u; k = k + 1u) {
                if (best_strength[k] < weakest_val) {
                    weakest_val = best_strength[k];
                    weakest_idx = k;
                }
            }

            // Bytt den ut hvis vi fant en sterkere relasjon
            if (relational_strength > weakest_val) {
                best_strength[weakest_idx] = relational_strength;
                best_index[weakest_idx] = j;
            }
        }
    }

    // Nå som loopen er ferdig, bygger vi The Web for VÅRE BEVISTE TOPP 6!
    for (var k: u32 = 0u; k < 6u; k = k + 1u) {
        if (best_strength[k] > 0.0) {
            let j = best_index[k];
            let b = entities[j];

            let current = atomicLoad(&draw_cmd.instance_count);
            let max_links = arrayLength(&links);
            
            if (current < max_links) {
                let idx = atomicAdd(&draw_cmd.instance_count, 1u);
                if (idx < max_links) {
                    links[idx].a = a.pos;
                    links[idx].b = b.pos;
                    links[idx].strength = best_strength[k]; 
                } else {
                    atomicSub(&draw_cmd.instance_count, 1u);
                }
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
    if (i >= arrayLength(&entities)) { return; }

    let e = entities[i];
    
    if (e.params.x < 0.01) { 
        screen_nodes[i].scale = -1.0; 
        return; 
    }

    let v = e.pos.xyz - camera.pos.xyz;
    let depth = dot(v, camera.forward.xyz);

    if (depth < 1.0) {
        screen_nodes[i].scale = -1.0;
        return;
    }

    let scale = 1000.0 / depth;
    screen_nodes[i].pos = vec2<f32>(dot(v, camera.right.xyz) * scale, dot(v, camera.up.xyz) * scale);
    screen_nodes[i].scale = scale;
    screen_nodes[i].coherence = e.params.y;
}

////////////////////////////////////////////////////////////////////////
// PASS 5 — RENDER STJERNER
////////////////////////////////////////////////////////////////////////
struct VertexInput {
    @location(0) pos: vec2<f32>,
    @location(1) scale: f32,
    @location(2) coherence: f32,
};

struct VertexOutput {
    @builtin(position) clip_pos: vec4<f32>,
    @location(0) color: vec4<f32>,
    @location(1) uv: vec2<f32>,
};

@vertex
fn vs_main(@builtin(vertex_index) v_idx: u32, instance: VertexInput) -> VertexOutput {
    var pos = array<vec2<f32>, 4>(vec2<f32>(-1.0, -1.0), vec2<f32>( 1.0, -1.0), vec2<f32>(-1.0,  1.0), vec2<f32>( 1.0,  1.0));
    var out: VertexOutput;

    if (instance.scale < 0.0) { out.clip_pos = vec4<f32>(2.0, 2.0, 2.0, 1.0); return out; }

    let p = pos[v_idx];
    let radius = max(1.0, instance.scale) / 150.0; 
    out.clip_pos = vec4<f32>(instance.pos.x / 1000.0 + p.x * radius, instance.pos.y / 1000.0 + p.y * radius, 0.0, 1.0);
    out.uv = p;

    let r = clamp(instance.coherence * 2.0, 0.0, 1.0);
    let g = clamp(0.4 + instance.scale * 0.1, 0.0, 1.0);
    out.color = vec4<f32>(r, g, 1.0, 1.0);

    return out;
}

@fragment
fn fs_main(in: VertexOutput) -> @location(0) vec4<f32> {
    let dist = length(in.uv);
    if (dist > 1.0) { discard; }
    let alpha = 1.0 - dist;
    return vec4<f32>(in.color.rgb * alpha, alpha);
}

////////////////////////////////////////////////////////////////////////
// PASS 6 — RENDER THE WEB (LINJER)
////////////////////////////////////////////////////////////////////////
@group(0) @binding(0) var<uniform> render_camera: Camera;

struct LineOutput {
    @builtin(position) clip_pos: vec4<f32>,
    @location(0) color: vec4<f32>,
};

@vertex
fn vs_line_main(
    @builtin(vertex_index) v_idx: u32,
    @location(3) a: vec4<f32>,
    @location(4) b: vec4<f32>,
    @location(5) strength: f32
) -> LineOutput {
    var out: LineOutput;

    let va = a.xyz - render_camera.pos.xyz;
    let vb = b.xyz - render_camera.pos.xyz;

    let depth_a = dot(va, render_camera.forward.xyz);
    let depth_b = dot(vb, render_camera.forward.xyz);

    if (depth_a < 5.0 || depth_b < 5.0) {
        out.clip_pos = vec4<f32>(2.0, 2.0, 2.0, 1.0);
        return out;
    }

    var world_pos: vec3<f32>;
    if (v_idx == 0u) {
        world_pos = a.xyz;
    } else {
        world_pos = b.xyz;
    }

    let v = world_pos - render_camera.pos.xyz;
    let depth = dot(v, render_camera.forward.xyz);
    let right = dot(v, render_camera.right.xyz);
    let up = dot(v, render_camera.up.xyz);

    out.clip_pos = vec4<f32>(right, up, depth * 0.5, depth);
    
    let fade = clamp(1.0 - depth / 8000.0, 0.0, 1.0);
    let alpha = strength * fade * 0.6;
    
    out.color = vec4<f32>(0.3 * alpha, 0.7 * alpha, 1.0 * alpha, alpha);

    return out;
}

@fragment
fn fs_line_main(in: LineOutput) -> @location(0) vec4<f32> {
    return in.color;
}