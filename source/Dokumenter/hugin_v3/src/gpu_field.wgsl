struct Entity {
    pos: vec4<f32>,
    vel: vec4<f32>,
    data: vec4<f32>,
    target_pos: vec4<f32>,
};

struct Force {
    f: vec4<f32>,
};

struct ScreenNode {
    pos: vec2<f32>,
    scale: f32,
    coherence: f32,
};

struct Camera {
    pos: vec4<f32>,
    forward: vec4<f32>,
    right: vec4<f32>,
    up: vec4<f32>,
};

struct Link {
    a: vec4<f32>,
    b: vec4<f32>,
    strength: f32,
    _pad: vec3<f32>,
};

struct IndirectDraw {
    vertex_count: u32,
    instance_count: atomic<u32>,
    first_vertex: u32,
    first_instance: u32,
};

@group(0) @binding(0) var<storage, read_write> entities: array<Entity>;
@group(0) @binding(1) var<storage, read_write> forces: array<Force>;
@group(0) @binding(2) var<storage, read_write> screen_nodes: array<ScreenNode>;
@group(0) @binding(3) var<storage, read_write> links: array<Link>;
@group(0) @binding(4) var<uniform> camera: Camera;
@group(0) @binding(5) var<storage, read_write> draw_cmd: IndirectDraw;

@compute @workgroup_size(64)
fn compute_forces(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    let count = arrayLength(&entities);
    if (i >= count) { return; }

    let e = entities[i];
    var force = vec3<f32>(0.0);
    let dir = e.target_pos.xyz - e.pos.xyz;
    force += dir * 0.02;

    for (var j: u32 = 0u; j < count; j = j + 1u) {
        if (j == i) { continue; }
        let other = entities[j];
        let d = e.pos.xyz - other.pos.xyz;
        let dist = length(d) + 0.01;
        if (dist < 350.0) {
            force += normalize(d) * (1.5 / dist);
        }
    }
    let r = length(e.pos.xyz) + 0.001;
    force += (e.pos.xyz / r) * (e.data.x * 0.3 - e.data.y * 0.2);
    forces[i].f = vec4<f32>(force, 0.0);
}

@compute @workgroup_size(64)
fn integrate(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }
    var e = entities[i];
    var vel = (e.vel.xyz + forces[i].f.xyz * 0.05) * 0.96;
    e.pos = vec4<f32>(e.pos.xyz + vel, 0.0);
    e.vel = vec4<f32>(vel, 0.0);
    entities[i] = e;
}

@compute @workgroup_size(64)
fn build_web(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    let count = arrayLength(&entities);
    if (i >= count) { return; }
    let a = entities[i];
    if (a.data.x < 0.01) { return; }

    // j starter på i + 1 for å unngå å sjekke samme par to ganger (O(N^2) halvering)
    for (var j: u32 = i + 1u; j < count; j = j + 1u) {
        let b = entities[j];
        if (b.data.x < 0.01) { continue; }
        let diff = b.pos.xyz - a.pos.xyz;
        let dist_sq = dot(diff, diff);
        if (dist_sq > 360000.0) { continue; }
        let dist = sqrt(dist_sq);
        let strength = sqrt(a.data.y * b.data.y) * clamp(1.0 - dist / 600.0, 0.0, 1.0);
        if (strength < 0.05) { continue; }
        let idx = atomicAdd(&draw_cmd.instance_count, 1u);
        if (idx < arrayLength(&links)) {
            links[idx].a = a.pos;
            links[idx].b = b.pos;
            links[idx].strength = strength;
        }
    }
}

@compute @workgroup_size(64)
fn project_nodes(@builtin(global_invocation_id) id: vec3<u32>) {
    let i = id.x;
    if (i >= arrayLength(&entities)) { return; }
    let e = entities[i];
    let v = e.pos.xyz - camera.pos.xyz;
    let depth = dot(v, camera.forward.xyz);
    if (e.data.x < 0.01 || depth < 1.0) {
        screen_nodes[i].scale = -1.0;
        return;
    }
    let scale = 1000.0 / depth;
    screen_nodes[i].pos = vec2<f32>(dot(v, camera.right.xyz) * scale, dot(v, camera.up.xyz) * scale);
    screen_nodes[i].scale = scale;
    screen_nodes[i].coherence = e.data.y;
}

struct VertexOutput {
    @builtin(position) clip_pos: vec4<f32>,
    @location(0) color: vec4<f32>,
    @location(1) uv: vec2<f32>,
};

@vertex
fn vs_main(@builtin(vertex_index) v_idx: u32, @location(0) pos: vec2<f32>, @location(1) scale: f32, @location(2) coh: f32) -> VertexOutput {
    var quad = array<vec2<f32>, 4>(vec2(-1.,-1.), vec2(1.,-1.), vec2(-1.,1.), vec2(1.,1.));
    var out: VertexOutput;
    if (scale < 0.0) {
        out.clip_pos = vec4(2.0, 2.0, 2.0, 1.0);
        return out;
    }
    let p = quad[v_idx];
    out.clip_pos = vec4(pos.x/1000.0 + p.x*(max(1.0, scale)/150.0), pos.y/1000.0 + p.y*(max(1.0, scale)/150.0), 0.0, 1.0);
    out.uv = p;
    out.color = vec4(clamp(coh*2.0, 0.0, 1.0), clamp(0.4 + scale*0.1, 0.0, 1.0), 1.0, 1.0);
    return out;
}

@fragment
fn fs_main(in: VertexOutput) -> @location(0) vec4<f32> {
    let d = length(in.uv);
    if (d > 1.0) { discard; }
    return vec4(in.color.rgb * (1.0 - d), 1.0 - d);
}

struct LineOutput {
    @builtin(position) clip_pos: vec4<f32>,
    @location(0) color: vec4<f32>,
};

@vertex
fn vs_line_main(@builtin(vertex_index) v_idx: u32, @location(3) a: vec4<f32>, @location(4) b: vec4<f32>, @location(5) strength: f32) -> LineOutput {
    var out: LineOutput;
    let world_pos = select(b.xyz, a.xyz, v_idx == 0u);
    let v = world_pos - camera.pos.xyz;
    let depth = dot(v, camera.forward.xyz);
    if (depth < 0.1) {
        out.clip_pos = vec4(2.0, 2.0, 2.0, 1.0);
        return out;
    }
    let scale = 1000.0 / depth;
    out.clip_pos = vec4((dot(v, camera.right.xyz) * scale) / 1000.0, (dot(v, camera.up.xyz) * scale) / 1000.0, 0.0, 1.0);
    let alpha = strength * 0.4;
    out.color = vec4(0.3 * alpha, 0.7 * alpha, 1.0 * alpha, alpha);
    return out;
}

@fragment
fn fs_line_main(in: LineOutput) -> @location(0) vec4<f32> {
    return in.color;
}