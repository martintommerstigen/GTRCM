// =====================================================
// HUGIN 4.6 - GTRCM RELATIONAL OBSERVER
// =====================================================

// =====================================================
// 1. NODE PIPELINE (Gjenskaper Plasma-følelsen)
// =====================================================

// Må matche eksakt med Rust sin VertexBufferLayout for nodene
struct VertexInput {
    @location(0) pos: vec2<f32>,
    @location(1) energy: f32,
};

struct VSOut {
    @builtin(position) position: vec4<f32>,
    @location(0) uv: vec2<f32>,
    @location(1) energy: f32,
};

@vertex
fn vs_main(
    in: VertexInput,
    @builtin(vertex_index) vid: u32
) -> VSOut {
    // Quad for instancing (Triangle Strip)
    var quad = array<vec2<f32>, 4>(
        vec2<f32>(-1.0, -1.0),
        vec2<f32>( 1.0, -1.0),
        vec2<f32>(-1.0,  1.0),
        vec2<f32>( 1.0,  1.0)
    );

    let p = quad[vid];

    // Logaritmisk GTRCM puls-skalering for stabilitet
    let base_size = 0.005;
    let pulse_size = sqrt(max(in.energy, 0.0001)) * 0.025;
    let size = base_size + pulse_size;

    var out: VSOut;
    out.position = vec4<f32>(in.pos + p * size, 0.0, 1.0);
    out.uv = p;
    out.energy = in.energy;
    
    return out;
}

@fragment
fn fs_main(in: VSOut) -> @location(0) vec4<f32> {
    let d = length(in.uv);
    if (d > 1.0) { discard; }

    // Kjerne (Bright) og Corona (Soft glow)
    let core = exp(-d * 8.0);
    let corona = exp(-d * 2.5);

    let e = clamp(in.energy, 0.0, 3.0);

    // Fargeskift basert på energi (Kald blå -> Varm cyan/hvit)
    let color = vec3<f32>(
        0.1 + e * 0.4,       
        0.5 + e * 0.3,       
        1.0                  
    );

    // Blander kjernen med gløden for dyp visuell koherens
    let final_color = (color * corona * 0.6) + (vec3<f32>(1.0) * core * e);
    let alpha = corona * clamp(e * 2.0, 0.3, 1.0);

    return vec4<f32>(final_color, alpha);
}

// =====================================================
// 2. WEB PIPELINE (For relasjoner/LinkInput)
// =====================================================

// Må matche eksakt med Rust sin VertexBufferLayout for nett-lenkene
struct LinkInput {
    @location(2) pos_a: vec2<f32>,
    @location(3) pos_b: vec2<f32>,
    @location(4) strength: f32, 
};

struct LinkOutput {
    @builtin(position) position: vec4<f32>,
    @location(0) color: vec4<f32>,
};

@vertex
fn vs_line_main(
    in: LinkInput,
    @builtin(vertex_index) vid: u32
) -> LinkOutput {
    var out: LinkOutput;
    
    // Velger startpunkt (pos_a) eller sluttpunkt (pos_b) for streken
    var pos = in.pos_a;
    if (vid != 0u) {
        pos = in.pos_b;
    }

    out.position = vec4<f32>(pos, 0.1, 1.0);

    // Dynamisk opacity for streken
    let alpha = clamp(in.strength * 2.0, 0.0, 0.8);
    out.color = vec4<f32>(0.2 * alpha, 0.6 * alpha, 0.9 * alpha, alpha);

    return out;
}

@fragment
fn fs_line_main(in: LinkOutput) -> @location(0) vec4<f32> {
    return in.color;
}