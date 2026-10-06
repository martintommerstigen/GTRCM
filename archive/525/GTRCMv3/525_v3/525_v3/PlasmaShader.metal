//
//  PlasmaShader.metal
//  525_v3
//
//  Created by Martin Tømmerstigen on 23/03/2026.
//
#include <metal_stdlib>
using namespace metal;

struct VertexOut {
    float4 position [[position]];
};

vertex VertexOut vertex_main(uint vertexID [[vertex_id]]) {

    float2 positions[6] = {
        {-1.0, -1.0},
        { 1.0, -1.0},
        {-1.0,  1.0},
        {-1.0,  1.0},
        { 1.0, -1.0},
        { 1.0,  1.0}
    };

    VertexOut out;
    out.position = float4(positions[vertexID], 0, 1);
    return out;
}

struct PlasmaUniforms {
    float coherence;
    float energy;
    float flow;
    float time;
    float2 resolution;
};

fragment float4 plasma_fragment(
    constant PlasmaUniforms& u [[buffer(0)]],
    float4 position [[position]]
) {

    // ✅ riktig koordinatsystem
    float2 uv = position.xy / u.resolution;

    float t = u.time;

    // 🔥 DEG (nederst)
    float2 you = float2(0.5, 0.9);

    // 🔥 525 (øverst)
    float2 other = float2(0.5, 0.1);

    float d1 = distance(uv, you);
    float d2 = distance(uv, other);

    // 🔥 bølger fra begge
    float wave1 = sin(d1 * 20.0 - t * 4.0);
    float wave2 = sin(d2 * 20.0 - t * 4.0);

    float wave = wave1 + wave2;

    // 🔥 base felt
    float base =
        sin(uv.x * 10 + t) +
        sin(uv.y * 10 + t * 1.3);

    float v = base + wave * u.energy * 2.0;

    float3 color = float3(
        0.5 + 0.5 * sin(v + u.energy),
        0.5 + 0.5 * sin(v + u.coherence),
        0.5 + 0.5 * sin(v + u.flow)
    );

    return float4(color, 1.0);
}
